---
name: get-gene-data
description: Use when preparing rice gene data from an MSU locus ID for haplotyping preprocessing, including protein FASTA, region BED, CDS loci, and CDS nucleotide files.
---

# get-gene-data

根据一个水稻基因 MSU_ID，整理该基因单倍型分析前需要的基础数据。

原始命名意图：`get_gene_data`。为兼容 Agent Skills 解析器，本 skill 的正式名称使用连字符：`get-gene-data`。

## 适用场景

当用户提供类似 `LOC_Os01g15830` 的 MSU_ID，并希望生成以下文件时，使用这个 skill：

- `protein.faa`
- `MSU_ID_region.bed`
- `MSU_ID_CDS`
- `MSU_ID_CDS_nucleotide`

## 工作流程

详细流程见 `workflow.md`。

核心步骤：

1. 接受水稻基因 MSU_ID。
2. 从 Rice Genome Annotation Project 检索 Locus name、Chromosome、CDS Coordinates 和 protein。
3. 根据 Locus name 从本地 MSU7 GFF3 文件提取该转录本 CDS 区域。
4. 使用 `pyfaidx` 从本地 MSU7 参考基因组文件提取 CDS 核酸序列。

## 目录约定

默认输出到当前项目：

```text
data/MSU_ID/
```

如果项目已有候选基因结果目录，也可以输出到：

```text
data/final_candidate_genes/MSU_ID/
```

## 可参考文件

- `workflow.md`：完整中文工作流程。
- `reference.md`：字段解释、输入输出约定和注意事项。
- `examples.md`：示例任务和 LOC_Os08g31030 示例输出说明。
- `scripts/get_gene_data_local.py`：本地 GFF3、CDS、FASTA 提取脚本模板。
- `example_outputs/LOC_Os08g31030/`：示例输出文件。

## 执行原则

- 不虚构网页检索结果；如果网页抓取失败，应提示用户手动提供 Locus name、Chromosome、CDS Coordinates 或 protein。
- 临时文件 `gene_cds_temp.txt` 使用后必须删除。
- protein 序列末尾如果有 `*`，保存时删除最后一个 `*`。
- 使用 `pyfaidx` 替代 `samtools faidx`，尽量保持类似 `chr:start-end` 的提取习惯。
- 文件命名统一使用 MSU_ID 作为前缀。

## 默认本地资源

默认本地资源路径写在 `reference.md` 和脚本参数中。执行时应优先检查路径是否存在，不要在未确认文件存在时继续运行。
