"""Gemini REST TTS. Credentials stay in the process; no browser or SDK required."""
import argparse
import base64
import getpass
import io
import json
import os
from pathlib import Path
import sys
import subprocess
import urllib.error
import urllib.request
import wave

ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = 'https://generativelanguage.googleapis.com/v1beta/interactions'
STYLE = '自然普通话，像年轻科技编辑向同事分享新闻。温暖、轻松、有交流感，语速适中，句间短暂停顿，重点词轻微强调。避免播音腔和广告腔。只朗读正文。'

SAMPLE = 'AI 购物，正在从推荐走向成交。对我们来说，关键是让商品信息更清楚，让客户真正看到变化。'


def make_payload(text, voice, model, style):
    return {'model': model, 'input': [{'type': 'user_input', 'content': [
        {'type': 'text', 'text': text, 'annotations': [{'type': 'speech_metadata', 'style': style}]}]}],
        'response_format': {'type': 'audio'}, 'generation_config': {'speech_config': [{'voice': voice}]}}


def extract_audio(response):
    blocks = [c for s in response.get('steps', []) if s.get('type') == 'model_output'
              for c in s.get('content', []) if c.get('type') == 'audio' and c.get('data')]
    if not blocks:
        raise ValueError('API 未返回音频；未写入文件。请检查模型、音色及内容限制。')
    data = base64.b64decode(blocks[-1]['data'], validate=True)
    with wave.open(io.BytesIO(data), 'rb') as wav:
        duration = wav.getnframes() / wav.getframerate()
        if duration <= 0 or len(wav.readframes(wav.getnframes())) != wav.getnframes()*wav.getnchannels()*wav.getsampwidth():
            raise ValueError('WAV 音频为空或不完整。')
    return data, duration



def main():
    parser = argparse.ArgumentParser(description='调用 Gemini API 生成中文 WAV；每次执行一次付费请求，不自动重试。')
    parser.add_argument('--text', default=SAMPLE)
    parser.add_argument('--text-file', type=Path, help='UTF-8 口播稿；覆盖 --text')
    parser.add_argument('--voice', default='Kore')
    parser.add_argument('--model', default='gemini-3.8-flash-tts')
    parser.add_argument('--style', default=STYLE)
    parser.add_argument('--output', type=Path, default=ROOT/'output/narration.wav')
    parser.add_argument('--dry-run', action='store_true', help='只显示请求参数，不读取密钥、不调用 API')
    parser.add_argument('--execute', action='store_true', help='明确执行一次真实配音请求，可能计费，不重试')
    args = parser.parse_args()
    if not args.dry_run and not args.execute:
        parser.error('真实配音可能收费；确认当前调用后添加 --execute。可先 --dry-run')
    text = args.text_file.read_text(encoding='utf-8').strip() if args.text_file else args.text.strip()
    if not text:
        parser.error('口播稿不能为空')
    payload = make_payload(text, args.voice, args.model, args.style)
    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    if args.output.exists():
        parser.error('输出文件已存在，请用 --output 指定新文件，避免覆盖和重复消费。')
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not key and sys.stdin.isatty():
        key = getpass.getpass('请输入你自己的 Gemini API Key（不回显、不保存）：').strip()
    if not key:
        parser.error('缺少 GEMINI_API_KEY；可在交互终端安全输入。不要把密钥写入 HTML。')
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=180) as result:
            response = json.load(result)
    except urllib.error.HTTPError as error:
        # Never print raw responses, request headers, or credentials.
        hints = {401:'检查密钥及绑定服务账号是否启用',403:'检查 Gemini API 权限和项目访问状态',
                 429:'配额或速率限制；未自动重试',400:'检查模型、voice ID 和请求参数'}
        raise RuntimeError(f'Gemini HTTP {error.code}：{hints.get(error.code,"请求失败，未自动重试")}') from None
    except (urllib.error.URLError, TimeoutError):
        raise RuntimeError('网络请求未完成，未自动重试；结果可能已计费，请核查后再运行。') from None
    data, duration = extract_audio(response)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('xb') as file:
        file.write(data)
    print(f'已生成：{args.output.resolve()}（{duration:.2f} 秒）')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, RuntimeError, OSError) as error:
        print(f'生成失败：{error}', file=sys.stderr)
        sys.exit(1)
