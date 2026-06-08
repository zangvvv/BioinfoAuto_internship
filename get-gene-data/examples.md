# get_gene_data 示例

## 示例任务

用户请求：

```text
请使用 get_gene_data，根据 LOC_Os08g31030 获取 protein、region BED、CDS 位点和 CDS 核酸序列。
```

期望输出目录：

```text
data/LOC_Os08g31030/
```

或：

```text
data/final_candidate_genes/LOC_Os08g31030/
```

## 示例输出文件

本 skill 附带了一个真实项目中的示例输出目录：

```text
example_outputs/LOC_Os08g31030/
```

该目录中的文件来自：

```text
D:\AAA_codefile\github_project\haplotyping_skill\data\final_candidate_genes\LOC_Os08g31030
```

可用于观察输出格式，包括：

- `protein.faa`
- `LOC_Os08g31030_region.bed`
- `LOC_Os08g31030_CDS`
- `LOC_Os08g31030_CDS_nucleotide`

## 简历友好表述

可以将该实践描述为：

> 构建了一个面向水稻候选基因单倍型分析的数据准备 skill，能够根据 MSU_ID 整理 protein、基因区域 BED、CDS 位点和 CDS 核酸序列，并使用本地 GFF3、参考基因组和 pyfaidx 替代 samtools faidx 完成自动化前处理。

