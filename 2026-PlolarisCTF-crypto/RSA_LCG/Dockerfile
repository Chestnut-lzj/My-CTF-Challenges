# 使用官方轻量级 Python 镜像
FROM python:3.9-slim

# 安装 socat (用于网络转发)
RUN apt-get update && \
    apt-get install -y socat && \
    rm -rf /var/lib/apt/lists/*

# 安装题目所需的依赖 (Crypto 库)
RUN pip install pycryptodome --no-cache-dir

# 创建非 root 用户，提高安全性
RUN useradd -m ctf

# 设置工作目录
WORKDIR /home/ctf

# 将题目脚本复制到容器中
COPY task.py .

# 设置文件权限，确保只有拥有者可读写，其他人只读（可选，视情况而定）
RUN chown ctf:ctf task.py && chmod 550 task.py

# 设置环境变量，防止 Python 缓冲输出 (导致 nc 连上没反应)
ENV PYTHONUNBUFFERED=1

# 切换到非 root 用户
USER ctf

# 暴露容器内部端口
EXPOSE 1337

# 启动命令：使用 socat 监听 1337 端口，每次连接 fork 一个进程运行 python 脚本
CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:python task.py"]