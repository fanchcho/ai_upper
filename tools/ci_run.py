"""保留 CI 子命令原始退出码，并把失败日志发布为可读的检查注解。"""
import argparse
from pathlib import Path
import subprocess
import sys


def main():
    """日志缺失时仍保留真实异常；绝不将失败转为成功。"""
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', required=True)
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    Path(args.log).write_bytes(result.stdout)
    output = result.stdout.decode('utf-8', errors='replace')
    print(output, flush=True)
    if result.returncode:
        # 发布最后 30 行，分条防止 GitHub 截断前面的真实报错。
        for line in output.splitlines()[-30:]:
            value = line.replace('%', '%25').replace('\r', '%0D').replace('\n', '%0A')
            print('::error title=' + args.log + '::' + value[:3500], flush=True)
    return result.returncode


if __name__ == '__main__':
    raise SystemExit(main())
