---
title: CANN算子AI编程体验
layout: default
parent: misc其他
nav_order: -261215
# nav_exclude: true
---

# CANN算子AI编程体验
{: .no_toc }
`更新-261214` \| `发布-261214`

<!--  -->
<details markdown="block">
  <summary>✳️ toc</summary>
- TOC
{:toc}
</details>

---

## 简介
<br>
本文简要描述如何用AI辅助编程生成CANN算力的操作。有如下约定：

- 以 Windows 操作系统为例。 MacOS 也基本类似。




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


## 第 2 步 签署个人贡献者协议

1. 访问签署页面：[https://clasign.osinfra.cn/sign-cla/68cbd4a3dbabc050b436cdd4/individual↗](https://clasign.osinfra.cn/sign-cla/68cbd4a3dbabc050b436cdd4/individual)

2. 在页面底部，填写：

    - 姓名：**个人真实的中文姓名**
    - 邮箱：**gitcode 绑定的默认邮箱**
    - 验证码：检查邮件得到。如未看到，检查邮箱的垃圾邮件 / 邮箱地址是否输错，或者更换其他邮箱（详见“第 1 步 注册 GitCode 账号并绑定个人邮箱”推荐的邮箱）。

## 第 3 步 Fork（复制） CANN 官方仓库到自己的仓库中

1. 访问 CANN 官方仓库：[https://gitcode.com/cann/cann-outreach↗](https://gitcode.com/cann/cann-outreach)

2. 点 **Fork** → “+ 创建fork”，如下图所示：

    ![fork](./cann.assets/fork.jpg)

3. 默认值即可（项目名称 / 项目路径 / 项目介绍 / 选择要 Fork 的分支），然后点击 **创建Fork项目**

## 第 4 步 安装 Git 并建立本地工作区

1. 访问 [https://git-scm.com/install/windows↗](https://git-scm.com/install/windows)，安装 git。已安装 git 的同学，请跳过本步骤。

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

## 第 7 步 打开仓库文件夹并检出本场活动目录

1. 在 **PowerShell** 中切换目录到 `repo/cann-outreach`，比如：

    ![cd_cann-outreach](./cann.assets/cd_cann-outreach.jpg)


2. 在 **PowerShell**中，依次执行以下命令：

    ```bash
git sparse-checkout set --cone --sparse-index 2026/regional-outreach/jiangsu/CANN-Campus-Tour_Nanjing-University-Session
git checkout master
git status
    ```

## 第 8 步 在培训活动目录中新建个人文件夹

1. 在 **PowerShell** 中切换目录到此次培训活动的目录，比如：

    ![cd_nju](./cann.assets/cd_nju.jpg)

2. 新建个人文件夹。新文件夹用“个人姓名的拼音”。比如：

    ```bash
mkdir 个人姓名的拼音
    ```

    比如：（⚠️ 只是样例，不要复制如下2行）

    mkdir <font color="red">dongjunjie</font> `红色是你的姓名的拼音`

    ⚠️ 如果文件夹已存在，可以在“个人姓名的拼音”后面增加 `01` 或 `02` 等数字后，再尝试创建文件夹 

## 第 9 步 在 PowerShell 中安装 AtomCode

1. 在 **PowerShell** 中安装 AtomCode：

    ```bash
irm https://raw.atomgit.com/atomgit_atomcode/atomcode/raw/main/scripts/install.ps1 | iex
    ```

## 第 10 步 在 ai 文件夹中启动 AtomCode

1. 在 **PowerShell** 执行 `cd` 切换到 `ai` 目录

2. 执行以下指令启动 atomcode：

    ```bash
atomcode
    ```

## 第 11 步 登录 AtomCode 并找到输入框

1. 首次启动要求“使用 AtomGit 账号登录”

2. 在浏览器中按提示登录并授权

3. 输入框输入“你好”，确保 atomcode 能正常工作。如下图所示：

    ![atomcode_hello](./cann.assets/atomcode_hello.jpg)