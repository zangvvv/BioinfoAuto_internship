# get_gene_data 参考说明

## 输入字段

- `MSU_ID`：水稻 MSU 基因 ID，例如 `LOC_Os08g31030`。
- `Locus name`：具体转录本 ID，例如 `LOC_Os08g31030.1`。
- `Chromosome`：染色体编号或名称。
- `CDS Coordinates`：基因 CDS 区域坐标。

## 默认本地参考文件

```text
D:\AAA_codefile\nip_version7\all.gff3
D:\AAA_codefile\nip_version7\all.chrs.con
```

## 输出文件命名

```text
data/<MSU_ID>/protein.faa
data/<MSU_ID>/<MSU_ID>_region.bed
data/<MSU_ID>/<MSU_ID>_CDS
data/<MSU_ID>/<MSU_ID>_CDS_nucleotide
```

## region BED 格式

示例：

```text
chr     Start   End
8       19157206        19161819
```

## CDS POS 格式

示例：

```text
Chr8:19161602-19161671
Chr8:19160692-19161046
```

## 注意事项

- Rice Genome Annotation Project 网页结果应以实际检索为准。
- 如果网页无法自动解析，应让用户提供 Locus name、Chromosome、CDS Coordinates 和 protein。
- GFF3 中需要根据具体转录本 ID 匹配 CDS，不要只按基因 ID 粗略匹配。
- 负链基因需要注意 CDS 片段顺序和后续单倍型分析脚本的要求。
- `pyfaidx` 坐标通常是 Python 风格接口，但输出习惯应尽量模拟 `samtools faidx`。

