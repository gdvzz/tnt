---
title: s4k简要说明-2612
layout: default
parent: misc其他
nav_order: -261223
# nav_exclude: true
---

# s4k简要说明-2612
{: .no_toc }
`更新-261223` \| `发布-261223`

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

**1、下载 vpn 客户端**

下载网址：[https://www.leagsoft.com/doc/article/103107.html↗](https://www.leagsoft.com/doc/article/103107.html)

**2、安装 vpn 客户端（略）**

**3、配置 vpn 软件**

点击“+新建链接”

![vpn1](./mts4k4stu.assets/vpn1.jpg)

填写“远程网关”

地址：<font color="#0070c0">1.183.209.1</font><br>
端口：<font color="#0070c0">6443</font>

![vpn2](./mts4k4stu.assets/vpn2.jpg)

**4、连接 vpn**    

vpn 用户名 / 密码，通过私信方式发送。 ⚠️ **请勿扩散**

![vpn3](./mts4k4stu.assets/vpn3.jpg)

> 连接上述的 VPN 后，就可以访问 10.123.xxx.xxx 的 s4000 的服务器。 如同连接了学校的 VPN，就可以从校外访问校园网内的 172 开头的服务器。

### ssh登录
<br>
通过个人电脑上的 **终端terminal**，执行如下命令登录服务器。比如：

```bash
ssh -p <端口号> <用户名>@IP地址
```

比如：

ssh -p <font color="red">1234</font> <font color="red">zhangsan</font>@<font color="red">10.10.10.10</font> `红色文字替换为真实的端口号、用户名、IP地址`

> 假设 s4000 服务器的端口号是 `1234`，用户名是 `zhangsan`，s4000 服务器的 IP 地址是 `10.10.10.10`

s4000 服务器的端口号、用户名、初始密码、IP地址，通过私信方式发送。

或者使用其他软件，比如 MobaXterm（使用 Windows 系统）。更多详情请参考：[MobaXterm指南-ssh登录↗]。

### 下载

**下载整个 data 目录：**

```bash
scp -P <端口号> -r <用户名>@IP地址:/data ./
```

比如：

scp -P <font color="red">1234</font> -r <font color="red">zhangsan</font>@<font color="red">10.10.10.10</font>:/data ./ `红色文字替换为真实的端口号、用户名、IP地址`

> 假设 s4000 服务器的端口号是 `1234`，用户名是 `zhangsan`，s4000 服务器的 IP 地址是 `10.10.10.10`

> `-P` P是大写。ssh 中的 p 是小写。

**下载 data 目录中的某个文件（比如 result.json）：**

```bash
scp -P <端口号> -r <用户名>@IP地址:/data/result.json ./
```

比如：

scp -P <font color="red">1234</font> -r <font color="red">zhangsan</font>@<font color="red">10.10.10.10</font>:/data/result.json ./ `红色文字替换为真实的端口号、用户名、IP地址`

> 假设 s4000 服务器的端口号是 `1234`，用户名是 `zhangsan`，s4000 服务器的 IP 地址是 `10.10.10.10`

> `-P` P是大写。ssh 中的 p 是小写。

<br>
**‼️ 如果文件很大，不要直接下载到本机。直接下载就是使用了 vpn，vpn 的速度较慢。可以的方式：先下载到公网服务器/公网存储，然后从公网服务器/公网存储下载到本机。‼️**

除了 scp，还可以使用其他软件，比如 MobaXterm（使用 Windows 系统）。更多详情请参考：[MobaXterm指南-传文件↗]。

### 上传

和下载类似。此处从略。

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
[MobaXterm指南-传文件↗]: https://tnt.gdvzz.com/aikit/mobaxtermug.html#sftp