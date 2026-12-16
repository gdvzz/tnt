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