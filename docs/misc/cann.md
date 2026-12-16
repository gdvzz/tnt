---
title: CANN算子AI编程体验
layout: default
parent: misc其他
nav_order: -261215
# nav_exclude: true
---

# CANN算子AI编程体验
{: .no_toc }
`更新-261216` \| `发布-261214`

<!--  -->
<details markdown="block">
  <summary>✳️ 目录</summary>
- TOC
{:toc}
</details>

---

## 简介
<br>
本文简要描述如何用AI辅助编程生成CANN算力的操作。有如下约定：

- 以 Windows 11 操作系统为例。 MacOS 也基本类似。
- PowerShell 7。其他版本的 PowerShell 也可以。

大致流程：

- 将云上的华为CANN官方 git 仓库，fork 到云上的自己的 git 仓库，得到副本
- 将云上的自己的副本 git 仓库，clone（复制）到个人电脑的本地 git 仓库
- 在个人电脑上，借助 AI 编程工具（atomcode）开发一个新的 CANN 算子代码
- 将新的 CANN 算子代码，提交到个人电脑的本地 git 仓库
- 将个人电脑的本地 git 仓库，push（推送）到云上的自己的副本 git 仓库
- 再向云上的华为CANN官方 git 仓库，发起 pull request（合并请求）

---

## 第 1 步 注册 GitCode 账号并绑定个人邮箱

1. 访问 CANN 在 gitcode 上的主页：[https://gitcode.com/cann↗](https://gitcode.com/cann)。可以对 CANN 有初步了解。

2. 点击 **注册**（右上角）。（已有账号的，跳过本步骤）

    - 填写必要的信息
    - ⚠️ 注册要求的 **用户名**，建议是“英文字母和数字”，因为你在 gitcode 上的主页就是 `https://gitcode.com/用户名`

3. 点击 **登录**（右上角）

4. 登录后，点击 **头像**（右上角） → 点击 **个人设置**

5. 点击 **电子邮件**（左侧导航栏的第3个），然后添加邮箱，并设置**默认邮箱**（即，绑定个人邮箱）。如下图所示：

    ![setting_email.](./cann.assets/setting_email.jpg)

    - **默认邮箱**  （上图蓝框中）只能是一个。后面将多处需要用到。（可以添加多个邮箱）（本文样例：`13951031442@139.com`）
    - ✅ 默认邮箱，可以是：qq邮箱（华为建议）、163邮箱（华为建议），139邮箱（作者验证），……
    - ❌ 默认邮箱，不要是：outlook邮箱（作者验证），jiangnan.edu.cn 邮箱（华为建议），gmail（作者建议）
    - 默认邮箱，可以是/不要是，大概率和后续 CLA 签署（发验证码到邮箱）相关。比如，gitcode 邮件可到达 qq、163、139、outlook、jiangnan.edu.cn等；但 CLA 邮件无法到达 outlook 邮箱。

---

## 第 2 步 签署个人贡献者协议

1. 访问签署页面：[https://clasign.osinfra.cn/sign-cla/68cbd4a3dbabc050b436cdd4/individual↗](https://clasign.osinfra.cn/sign-cla/68cbd4a3dbabc050b436cdd4/individual)

2. 在页面底部，填写：

    - 姓名：**个人真实的中文姓名**
    - 邮箱：**gitcode 绑定的默认邮箱**
    - 验证码：检查邮件得到。如未看到，检查邮箱的垃圾邮件 / 邮箱地址是否输错，或者更换其他邮箱（详见“第 1 步 注册 GitCode 账号并绑定个人邮箱”推荐的邮箱）。

---

## 第 3 步 Fork（复制） CANN 官方仓库到自己的仓库中

1. 访问 CANN 官方仓库：[https://gitcode.com/cann/cann-outreach↗](https://gitcode.com/cann/cann-outreach)

2. 点 **Fork** → “+ 创建fork”，如下图所示：

    ![fork](./cann.assets/fork.jpg)

3. 默认值即可（项目名称 / 项目路径 / 项目介绍 / 选择要 Fork 的分支），然后点击 **创建Fork项目**

---

## 第 4 步 安装 Git 并建立本地工作区

1. 访问 [https://git-scm.com/install/windows↗](https://git-scm.com/install/windows)，安装 git。已安装 git 的同学，请跳过本步骤。

    或者从学院机房下载：（要连校园网）

    ```bash
wget http://172.18.144.18:8102/Git-2.56.1.2-64-bit.exe
    ```

2. 新建目录

    新建目录 `CANN`，并在 `CANN` 目录下再创建2个子目录 `repo` 和 `ai`。比如，在 `C:\Users\gdv2>` 新建如下：
    
    ```
    C:\USERS\GDV2\
    ├─CANN
    │  ├─repo 
    │  ├─ai
    ```
    
    目录用途说明：
    
    - CANN/repo：存放 git 仓库的文件。
    - CANN/ai：存放用 AtomCode（AI辅助编程工具）生成的 CANN 算子的文件。
    
    > CANN 目录的上级目录，没有要求。比如，可以在 `d:\` 或者 `d:\temp` 等新建 CANN 目录。

---

## 第 5 步 配置本地用户名和邮箱

1. 在 **PowerShell** 查看“本地用户名和邮箱”：

    ```bash
git config --global --get user.name
git config --global --get user.email
    ```

2. 在自己fork（复制）的仓库页面，点 **Clone**，然后复制蓝框内的 2行 git config 内容。如下图所示：

    ![config_name_email](./cann.assets/config_name_email.jpg)

3. 在 **PowerShell** 粘贴刚复制的内容，并按“回车键”执行，设置“本地用户名和邮箱”

    比如：（⚠️只是样例，不要复制如下2行）<br>
    git config --global user.name <font color="red">gdv2</font> `红色应该是你自己的用户名（账号）`<br> 
    git config --global user.email  <font color="red">13951031442@139.com</font>  `红色应该是你自己的邮箱` <br>

4. 在 **PowerShell** 再次查看“本地用户名和邮箱”是否设置了：

    ```bash
git config --global --get user.name
git config --global --get user.email
    ```


<!-- git config --global --unset user.name
git config --global --unset user.email -->

---

## 第 6 步 在 repo 文件夹中克隆自己的 Fork

1. 在 **PowerShell** 中切换到 **repo** 目录。比如：

    ```bash
PS C:\Users\gdv2> cd .\CANN\repo\
PS C:\Users\gdv2\CANN\repo> 
    ```

2. 复制仓库地址（如下蓝框内容）：

    ![clone](./cann.assets/clone.jpg)

3. 在 PowerShell 执行 git clone

    ```bash
git clone --no-checkout 你的仓库地址
    ```

    比如：<br>

    git clone --no-checkout https://gitcode.com/<font color="red">gdv2</font>/cann-outreach.git `红色应该是你自己的用户名（账号）`<br>

    执行输出样例：

    ![clone](./cann.assets/clone2.jpg)

---

## 第 7 步 打开仓库文件夹并检出本场活动目录

1. 在 **PowerShell** 中切换目录到 `repo/cann-outreach`，比如：

    ![cd_cann-outreach](./cann.assets/cd_cann-outreach.jpg)


2. 在 **PowerShell**中，依次执行以下命令：

    ```bash
git sparse-checkout set --cone --sparse-index 2026/regional-outreach/jiangsu/CANN-Campus-Tour_Nanjing-University-Session
git checkout master
git status
    ```

---

## 第 8 步 在培训活动目录中新建个人文件夹

1. 在 **PowerShell** 中切换目录到此次培训活动的目录，比如：

    相对路径如下：

    ```bash
.\CANN\repo\cann-outreach\2026\regional-outreach\jiangsu\CANN-Campus-Tour_Nanjing-University-Session
    ```

    ![cd_nju](./cann.assets/cd_nju.jpg)

2. 新建个人文件夹。新文件夹用“个人姓名的拼音”。比如：

    ```bash
mkdir 个人姓名的拼音
    ```

    比如：（⚠️ 只是样例，不要复制如下2行）

    mkdir <font color="red">dongjunjie</font> `红色是你的姓名的拼音`

    ⚠️ 如果文件夹已存在，可以在“个人姓名的拼音”后面增加 `01` 或 `02` 等数字后，再尝试创建文件夹 

---

## 第 9 步 在 PowerShell 中安装 AtomCode

1. 在 **PowerShell** 中安装 AtomCode：

    ```bash
irm https://raw.atomgit.com/atomgit_atomcode/atomcode/raw/main/scripts/install.ps1 | iex
    ```

---

## 第 10 步 在 ai 文件夹中启动 AtomCode

1. 在 **PowerShell** 执行 `cd` 切换到 `ai` 目录

2. 执行以下指令启动 atomcode：

    ```bash
atomcode
    ```

---

## 第 11 步 登录 AtomCode 并找到输入框

1. 首次启动要求“使用 AtomGit 账号登录”

2. 在浏览器中按提示登录并授权

3. 输入框输入“你好”，确保 atomcode 能正常工作。如下图所示：

    ![atomcode_hello](./cann.assets/atomcode_hello.jpg)

---

## 第 12 步 选择一个题目并发送提示词

1. 任选 1 个题目，复制该题的整段提示词（⚠️ 5选1，即可）

    <ins>《题目一 add_custom 算子》整段提示词</ins>（⚠️ 不要复制本行；复制下面整段提示词）

    请帮我开发一个 add_custom 算子，使用 Ascend C 编程语言实现，算子名称为 add_custom，对两个输入张量 x、y 执行逐元素加法，返回结果张量 z，数学公式为 z = x + y，其中 x、y、z 均为张量；Shape 形状为 2 维，如 [N2, N1]，数据类型为 float16，数据格式为 ND。本题只需生成完整工程文件，无需编译、运行算子或执行测试。工程根目录只包含 op_host/、op_kernel/、scripts/、build.sh、CMakeLists.txt、README.md 六项。op_host/ 存放 Host 侧实现和必要的 tiling 文件，op_kernel/ 存放 Kernel 侧实现，scripts/ 存放辅助脚本及测试或验证脚本。build.sh 是构建入口，CMakeLists.txt 是构建配置。请在 README.md 中说明算子功能、适用环境、编译命令和验证方法。测试脚本统一放在 scripts/，不另建 test/ 或 tests/。交付目录及其子目录不要包含 .git/、.gitignore、.gitattributes、.gitmodules、.gitkeep 等 Git 文件或元数据，也不要包含缓存、编译产物、日志、压缩包和无关文件。不要在课程仓库或交付目录中执行 git init。生成后请返回可供整目录复制的算子工程绝对路径和逐项文件清单。

    有时间可尝试其他题目：[topic.md](./cann.assets/topic.md)

2. 将提示词粘贴到 AtomCode 输入框，按 Enter 发送。

3. 等待 AtomCode 生成算子工程。

---

## 第 13 步 打开生成的算子工程 + 第 14 步 按标准模板检查算子根目录

1. 在 **PowerShell** 中切换到 `ai` 目录

2. 确保已经生成了 6 个交付件：3 个文件夹 + 3 个文件

    以《题目一》为例，切换到 `ai/add_custom`，可以看到：

    3 个文件夹：

    - **op_host 文件夹**：Host 侧实现及必要的 tiling 文件
    - **op_kernel 文件夹**：Kernel 侧实现
    - **scripts 文件夹**：必要辅助脚本和测试或验证脚本

    3 个文件：

    - **build.sh 文件**：	构建入口
    - **CMakeLists.txt 文件**：构建配置 注意大小写
    - **README.md 文件**：功能 环境 编译与验证说明

---

## 第 15 步 把完整算子目录复制到个人文件夹

1. 在 **PowerShell** 中切换到 `ai` 目录

2. 复制 add_custom 目录到“个人文件夹”

    ```bash
cp -r .\add_custom\ ..\repo\cann-outreach\2026\regional-outreach\jiangsu\CANN-Campus-Tour_Nanjing-University-Session\个人文件夹
    ```

    比如：

    cp -r .\add_custom\ ..\repo\cann-outreach\2026\regional-outreach\jiangsu\CANN-Campus-Tour_Nanjing-University-Session\<font color="red">dongjunjie01</font> `红字要替换为你的个人文件夹`

    ✅ 或者，在“文件管理器”的图形界面中进行复制操作。

---

## 第 16 步 回到个人文件夹上一级并精确 add + 第 17 步 用 git status 查看待提交文件

1. 在 **PowerShell** 中切换到 `CANN-Campus-Tour_Nanjing-University-Session` 目录（假定当前在 `ai` 目录）：

    ```bash
cd ..\repo\cann-outreach\2026\regional-outreach\jiangsu\CANN-Campus-Tour_Nanjing-University-Session
    ```

2. 可以先执行 git status 看看：

    ```bash
git status
    ```

    可以看到类似的 Untracked files 的信息：

    ```
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        dongjunjie01/
    ```

    > 样例 <font color="red">`dongjunjie01/`</font> 就是个人文件夹。以你实际的个人文件夹为准。

    > 还会有 “Changes not staged for commit:……”，不用管，请忽略。

3. 执行 git add

    ```bash
git add "个人文件夹"
    ```

    比如：

    git add "<font color='red'>dongjunjie01</font>/" `红字替换为你实际的个人文件夹`

    > 不用管请忽略这些：`warning: in the working copy of '2026/regional-outreach/jiangsu/CANN-Campus-Tour_Nanjing-University-Session/dongjunjie01/add_custom/CMakeLists.txt', LF will be replaced by CRLF the next time Git touches it`

4. 再执行 `git status`，就可以看到 10 行绿色信息。 

---

## 第 18 步 按规定格式提交 commit

1. 在 **PowerShell** 执行 git commit：

    ```bash
git commit -m "【2026江苏昇腾CANN高校开发者训练营-江南大学专场】你的真实的中文个人姓名"
    ```

    比如：

    git commit -m "【2026江苏昇腾CANN高校开发者训练营-江南大学专场】<font color="red">董俊杰</font>" `红色字体替换为你的真实的中文个人姓名`    

---

## 第 19 步 推送作业到个人仓库

1. 在 **PowerShell** 执行 git push：

    ```bash
git push
    ```

✳️ git push 时，如要求输入 “用户名 username”和“密码 password”，请参考如下步骤：

**1、“用户名 username”**：输入 gitcode.com 的用户名

**2、“密码 password”：**

- 点击 **头像**（右上角） → 点击 **个人设置**
- 点击 **访问令牌**（左侧导航栏的第8个）→ **+新建访问令牌**（右上角）
- **令牌名称**：输入 `token01`
- 点击 **新建访问令牌**（在底部）
- 复制蓝框内的一串字符（如下图）

![token](./cann.assets/token.jpg)

- 粘贴在“密码 password”那里，作为密码

---

## 第 20 步 从个人 Fork 发起 Pull Request + 第 21 步 核对标题并创建 PR

1. gitcode.com → 点击 **头像**（右上角） → 点击 **我的项目** → 点开 “cann-outreachFork”那个项目

    继续一层一层点开，确保 “6 个交付件：3 个文件夹 + 3 个文件”，上传到 gitcode.com 了。

    然后点击 **Pull Requests**，如下图所示：

    ![pr](./cann.assets/pr.jpg)

2. 点击 **+ 新建Pull Request** → 点击 **下一步**

3. **请填写Pull Request标题**：输入 "【2026江苏昇腾CANN高校开发者训练营-江南大学专场】你的真实的中文个人姓名"

    比如：【2026江苏昇腾CANN高校开发者训练营-江南大学专场】<font color="red">董俊杰</font>" `红色字体替换为你的真实的中文个人姓名`   

    ![pr2](./cann.assets/pr2.jpg)

4. 点击 **创建**（靠近底部）

5. 复制浏览器地址（**PR地址**）（如下图绿框），发给董俊杰老师（13951031442，手机微信同号）

    ![pr3](./cann.assets/pr3.jpg)

---

## ✅ 4个信息：发给董俊杰老师（13951031442，手机微信同号）

1. **PR地址**：类似 `https://gitcode.com/cann/cann-outreach/pull/8050`
2. **姓名**
3. **学号**
4. **gitcode.com 的用户名（账号）**

---

## 参考信息

- 如有需要可参考：[CANN算子开发实操手册.docx](./cann.assets/CANN算子开发实操手册.docx)
- 操作过程中，如需协助，可联系：董俊杰老师（13951031442，手机微信同号）
- 华为人才在线 - [Ascend C算子开发教程（初级）↗](https://e.huawei.com/cn/talent/ict-academy/#/ict-courses-detail?courseId=--qJfMXN5PshkH3F9Yreg8CfVp8)
- 华为人才在线 - [Ascend C算子开发教程（中级）↗](https://e.huawei.com/cn/talent/ict-academy/#/ict-courses-detail?courseId=A4B6pkf6IKjdrM5n4JlCX-Hxke4)

<span style="font-size:12px; color:#999">THE END</span>