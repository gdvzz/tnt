---
title: s4000-2612
layout: default
parent: misc其他
nav_order: -261203
# nav_exclude: true
---

# s4000-2612
{: .no_toc }
`更新-261204` \| `发布-261203`

<!--  -->
<details markdown="block">
  <summary>✳️ 目录</summary>
- TOC
{:toc}
</details>

---

## 简介
<br>
本文档是关于 s4000 服务器如何使用的简要说明。

[🔝](#top)

---

## 主要事项
<b>
请大家遵守：

- 🚫 **不要修改宿主机（s4000 服务器）的环境**
- ✅ 请在 docker 容器中开展相关工作。

[🔝](#top)

---

## 简要步骤

### 连接 VPN
<br>
参考如下步骤：

- 参考《1.1. HS机房-SSL VPN使用手册 V1.0 - 副本.pdf》，下载、安装、配置 VPN 软件；
- VPN 账号和密码，通过私信方式发送。 ⚠️ **请勿扩散**

> 连接《1.1. HS机房-SSL VPN使用手册 V1.0 - 副本.pdf》所述的 VPN 后，就可以访问 10.123.xxx.xxx 的 s4000 的服务器。 如同连接了学校的 VPN，就可以从校外访问校园网内的 172 开头的服务器。

### ssh登录服务器
<br>
通过个人电脑上的 **终端terminal**，执行如下命令登录服务器：

```bash
ssh gdv2@10.123.123.123
```

> 假设 s4000 服务器的账号是 `gdv2`，s4000 服务器的 IP 地址是 `10.123.123.123`

> s4000 服务器的账号、初始密码、IP地址，通过私信方式发送。

或者使用其他软件，比如 MobaXterm（使用 Windows 系统）。更多详情请参考：[MobaXterm指南-ssh登录↗]。

### 启动docker容器
<br>
依次执行以下命令：

```bash
## 启动docker容器
docker run -itd --privileged --net host --runtime=mthreads \
  --name vllm-1130 -w /workspace \
  -v /data:/data --shm-size=16g \
  --entrypoint /usr/bin/sleep \
  --env MTHREADS_VISIBLE_DEVICES=all \
  -e MTHREADS_DRIVER_CAPABILITIES=compute,utility \
  registry.mthreads.com/mcconline/vllm-openai:v0.32.0-amd64-qy-musa5.2.0 \
  infinity

## 进入docker容器
docker exec -it vllm-1130 bash

## 在docker容器中执行以下命令
vllm --version
musaInfo
```

如上述命令输出正常，则可以在 docker 容器开展相关工作。

⚠️ **如有报错，或者账号权限不足，请联系董老师协助**

> 每个服务器已拉取了镜像 registry.mthreads.com/mcconline/vllm-openai:v0.32.0-amd64-qy-musa5.2.0。不必重新拉取。

> vllm-1130 是 docker 容器的样例名字。建议大家使用自己偏爱的名字，避免重名。

> 261204-81服务器容器已正常。// 81服务器的容器尚不正常。其他服务器的容器都正常。

[🔝](#top)

---

## 使用参考

### 查看GPU信息

```bash
mthreads-gmi
```

### 账号（用户）管理
<br>
以下是一些 Linux 命令汇总，供参考。


<!-- 1、增加账号（比如账号 gdv2）： -->

```bash
sudo adduser johndoe # 增加账号 johndoe
sudo deluser johndoe # 删除账号。加特定参数可同时删除 HOME 目录
```

```bash
sudo usermod -aG render,video johndoe # 账号 johndoe 加入 render 和 video 组，然后就可执行 mthreads-gmi
sudo usermod -aG docker johndoe       # 账号 johndoe 加入 docker 组，就能执行 docker 相关命令
sudo usermod -aG sudo johndoe         # 账号 johndoe 加入 sudo 组，就能执行提权 sudo 命令
```

```bash
sudo chown johndoe:johndoe /data/johndoe # /data/johndoe 目录的所有者改为 johndoe
```

### 容器

使用1张卡：

```bash
docker run -itd --net host --runtime=mthreads \
  --name vllm-gdv2-70-gpu0 -w /workspace \
  -v /data:/data --shm-size=16g \
  --entrypoint /usr/bin/sleep \
  -e MTHREADS_VISIBLE_DEVICES=0 \
  -e MUSA_VISIBLE_DEVICES=0 \
  -e MTHREADS_DRIVER_CAPABILITIES=compute,utility \
  registry.mthreads.com/mcconline/vllm-openai:v0.32.0-amd64-qy-musa5.2.0 \
  infinity
```

> -e MTHREADS_VISIBLE_DEVICES=0 以及 -e MUSA_VISIBLE_DEVICES=0，表示使用第 0 号卡（0 到7）。

[🔝](#top)

---

## 参考信息

1. 容器相关手册：vLLM-MT%20大模型推理服务文档V2.4-261130.pdf（请联系董老师获取）

2. musa的使用文档，https://docs.mthreads.com/musa-sdk/version-5.2.0/introduction

3. torch的使用文档，https://docs.mthreads.com/torchmusa/torchmusa-doc-online/introduction

[🔝](#top)

---

<!--  -->
<span style="font-size:12px; color:#999">THE END</span>

<!--  -->
[MobaXterm指南-ssh登录↗]: https://tnt.gdvzz.com/aikit/mobaxtermug.html#ssh