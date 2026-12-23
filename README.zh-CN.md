# AcademicGravity

[English](README.md) · [Türkçe](README.tr.md) · **简体中文** · [Español](README.es.md) · [Italiano](README.it.md)

**适用于 Google Antigravity 的五项学术研究技能**

从一个研究问题、一批文献记录或一篇初稿开始。你可以只处理一项任务，也可以在每个阶段检查结果，逐步完成论文修订。

[**v1.3.0**](https://github.com/yonetici/AcademicGravity/releases/tag/v1.3.0) · [验证报告](audit/release-v13.md) · [示例](antigravity/EXAMPLES-PROMPTS.md) · [更新日志](antigravity/CHANGELOG-port.md) · [参与贡献](CONTRIBUTING.md)

| 技能|适用场景 |
|---|---|
| `deep-research` | 比较证据、核查论断并规划系统综述。 |
| `sr-screener` | 根据纳入和排除标准筛选文献，记录排除理由。 |
| `academic-paper` | 拟定论文提纲、核查引用或起草审稿意见回复。 |
| `academic-paper-reviewer` | 模拟同行评审，逐条检查修订是否回应了审稿意见。 |
| `academic-pipeline` | 协调研究、写作、评审和修订工作。 |

## 选择一种安装方式

只需下载并解压一个 ZIP 文件。插件包含会话启动提示和写入检查。若仅在单个项目中使用，可选择独立技能包。请在解压所得文件夹的上级目录运行插件命令。

### [插件 · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.3.0/academic-research-skills-plugin-v1.3.0.zip)

```bash
agy plugin validate --strict ./academic-research-skills
agy plugin install ./academic-research-skills
```

### [独立技能包 · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.3.0/academic-research-skills-antigravity-v1.3.0.zip)

在项目根目录运行以下命令，将示例路径替换为安装脚本的实际路径。若要用于所有项目，请改用 `--global`。

```bash
bash /path/to/academicgravity/install.sh --workspace
```

## 首次使用

新建会话，输入 `/skills` 查看技能列表。可以先试试以下虚构的研究主题。

> 请使用 academic-paper 为一章关于学生记笔记方法的文献综述拟定提纲。动笔前先问我有哪些参考文献。

第一次回复应询问你已有的文献。如果调用了其他技能，请明确指定技能名称和模式。

## 测试范围

打包前和解压后均通过了 172 项检查。插件也通过了 CLI 严格验证。58 条静态测试提示覆盖 35 种模式。尚未测量模型在真实会话中的准确率。

请逐条核实引用。模拟评审不能替代独立的人工评审。分享保密稿件前请先获得许可。写入检查在解析出错时可能会放行操作。

## 从源码构建

在克隆的仓库中使用 Python 3.13、Git、Bash、zip、unzip 和 Antigravity CLI。

```bash
git submodule update --init
python3.13 -m venv .venv313
.venv313/bin/python -m pip install -r requirements.txt
REQUIRE_AGY=1 tools/run_all_tests.sh
```

## 许可与署名

本项目改编自 Cheng-I Wu 的作品 [academic-research-skills](https://github.com/Imbad0202/academic-research-skills). 须署名，仅限非商业用途。 [CC BY-NC 4.0](LICENSE) · [NOTICE](NOTICE.md)
