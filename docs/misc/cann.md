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

## 第 12 步 选择一个题目并发送提示词

1. 任选 1 个题目，复制该题的整段提示词（⚠️ 5选1，即可）

    <ins>👇《题目一 add_custom 算子》整段提示词 👇</ins>

    请帮我开发一个 add_custom 算子，使用 Ascend C 编程语言实现，算子名称为 add_custom，对两个输入张量 x、y 执行逐元素加法，返回结果张量 z，数学公式为 z = x + y，其中 x、y、z 均为张量；Shape 形状为 2 维，如 [N2, N1]，数据类型为 float16，数据格式为 ND。本题只需生成完整工程文件，无需编译、运行算子或执行测试。工程根目录只包含 op_host/、op_kernel/、scripts/、build.sh、CMakeLists.txt、README.md 六项。op_host/ 存放 Host 侧实现和必要的 tiling 文件，op_kernel/ 存放 Kernel 侧实现，scripts/ 存放辅助脚本及测试或验证脚本。build.sh 是构建入口，CMakeLists.txt 是构建配置。请在 README.md 中说明算子功能、适用环境、编译命令和验证方法。测试脚本统一放在 scripts/，不另建 test/ 或 tests/。交付目录及其子目录不要包含 .git/、.gitignore、.gitattributes、.gitmodules、.gitkeep 等 Git 文件或元数据，也不要包含缓存、编译产物、日志、压缩包和无关文件。不要在课程仓库或交付目录中执行 git init。生成后请返回可供整目录复制的算子工程绝对路径和逐项文件清单。


    <ins>👇《题目二 atanh 算子》整段提示词👇</ins>

    请帮我实现一个 atanh 算子，使用 AscendC 框架开发，算子名称为 atanh，输入输出为一个输入、一个输出，Shape 形状为 4 维，如 [N4, N3, N2, N1]，数据类型为 float16，数据格式为 ND。本题只需生成完整工程文件，无需编译、运行算子或执行测试。工程根目录只包含 op_host/、op_kernel/、scripts/、build.sh、CMakeLists.txt、README.md 六项。op_host/ 存放 Host 侧实现和必要的 tiling 文件，op_kernel/ 存放 Kernel 侧实现，scripts/ 存放辅助脚本及测试或验证脚本。build.sh 是构建入口，CMakeLists.txt 是构建配置。请在 README.md 中说明算子功能、适用环境、编译命令和验证方法。测试脚本统一放在 scripts/，不另建 test/ 或 tests/。交付目录及其子目录不要包含 .git/、.gitignore、.gitattributes、.gitmodules、.gitkeep 等 Git 文件或元数据，也不要包含缓存、编译产物、日志、压缩包和无关文件。不要在课程仓库或交付目录中执行 git init。生成后请返回可供整目录复制的算子工程绝对路径和逐项文件清单。

    <ins>👇《题目三 Gcd 算子（gcd123）》整段提示词 👇</ins>

    请帮我新开发一个 Gcd 求最大公约数的算子，使用 AscendC 框架开发，算子名称为 gcd123，功能为求最大公约数，输入输出为 2 个输入、1 个输出，输入参数为 self、other，输出参数为 out；Shape 形状为 4 维，如 [N4, N3, N2, N1]；两个输入参数 self 和 other 的 Shape 需满足 Broadcast 关系，输出参数 out 的 Shape 需与 self 和 other 进行 Broadcast 后的 Shape 一致；数据类型为 float16，数据格式为 ND。本题只需生成完整工程文件，无需编译、运行算子或执行测试。工程根目录只包含 op_host/、op_kernel/、scripts/、build.sh、CMakeLists.txt、README.md 六项。op_host/ 存放 Host 侧实现和必要的 tiling 文件，op_kernel/ 存放 Kernel 侧实现，scripts/ 存放辅助脚本及测试或验证脚本。build.sh 是构建入口，CMakeLists.txt 是构建配置。请在 README.md 中说明算子功能、适用环境、编译命令和验证方法。测试脚本统一放在 scripts/，不另建 test/ 或 tests/。交付目录及其子目录不要包含 .git/、.gitignore、.gitattributes、.gitmodules、.gitkeep 等 Git 文件或元数据，也不要包含缓存、编译产物、日志、压缩包和无关文件。不要在课程仓库或交付目录中执行 git init。生成后请返回可供整目录复制的算子工程绝对路径和逐项文件清单。

    <ins>👇《题目四 Relu 算子》整段提示词 👇</ins>

    请帮我开发一个 Relu 算子，使用 AscendC 框架开发，算子名称为 Relu，输入输出为一个输入、一个输出，Shape 形状为 4 维，如 [N4, N3, N2, N1]，数据类型为 float16，数据格式为 ND。本题只需生成完整工程文件，无需编译、运行算子或执行测试。工程根目录只包含 op_host/、op_kernel/、scripts/、build.sh、CMakeLists.txt、README.md 六项。op_host/ 存放 Host 侧实现和必要的 tiling 文件，op_kernel/ 存放 Kernel 侧实现，scripts/ 存放辅助脚本及测试或验证脚本。build.sh 是构建入口，CMakeLists.txt 是构建配置。请在 README.md 中说明算子功能、适用环境、编译命令和验证方法。测试脚本统一放在 scripts/，不另建 test/ 或 tests/。交付目录及其子目录不要包含 .git/、.gitignore、.gitattributes、.gitmodules、.gitkeep 等 Git 文件或元数据，也不要包含缓存、编译产物、日志、压缩包和无关文件。不要在课程仓库或交付目录中执行 git init。生成后请返回可供整目录复制的算子工程绝对路径和逐项文件清单。

    <ins>👇《题目五 InplaceRsqrt 原位算子》整段提示词 👇</ins>

    请帮我开发一个 InplaceRsqrt 算子（AscendC），原位计算 1/sqrt(x)，并覆盖输入张量；Shape 形状为 4 维，如 [N4, N3, N2, N1]，数据类型为 float16，数据格式为 ND，输入参数为 LocalTensor<T> self (T = half)；使用 vrsqrt 或等效向量指令，批量向量化，避免标量循环，直接修改 self 内存；输出完整代码文件和编译命令。本题只需生成完整工程文件，无需编译、运行算子或执行测试。工程根目录只包含 op_host/、op_kernel/、scripts/、build.sh、CMakeLists.txt、README.md 六项。op_host/ 存放 Host 侧实现和必要的 tiling 文件，op_kernel/ 存放 Kernel 侧实现，scripts/ 存放辅助脚本及测试或验证脚本。build.sh 是构建入口，CMakeLists.txt 是构建配置。请在 README.md 中说明算子功能、适用环境、编译命令和验证方法。测试脚本统一放在 scripts/，不另建 test/ 或 tests/。交付目录及其子目录不要包含 .git/、.gitignore、.gitattributes、.gitmodules、.gitkeep 等 Git 文件或元数据，也不要包含缓存、编译产物、日志、压缩包和无关文件。不要在课程仓库或交付目录中执行 git init。生成后请返回可供整目录复制的算子工程绝对路径和逐项文件清单。


2. 将提示词粘贴到 AtomCode 输入框，按 Enter 发送。

3. 等待 AtomCode 生成算子工程。

  