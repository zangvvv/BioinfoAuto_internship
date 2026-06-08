# get_gene_data 工作流程

## 1. 接受 MSU_ID

接受一个水稻基因 MSU_ID，例如：

```text
LOC_Os01g15830
```

创建该基因的数据目录：

```text
data/<MSU_ID>/
```

或根据项目约定创建：

```text
data/final_candidate_genes/<MSU_ID>/
```

## 2. 从网页检索基因信息

根据 MSU_ID 从以下网址搜索该基因：

```text
https://rice.uga.edu/analyses_search_locus.shtml
```

需要提取：

- Locus name，例如：`LOC_Os01g15830.1`
- Chromosome
- CDS Coordinates
- Protein sequence

保存要求：

- 将 protein 保存为：

  ```text
  data/<MSU_ID>/protein.faa
  ```

- protein 末尾如果有 `*`，删除最后一个 `*`。

- 将 Chromosome 和 CDS Coordinates 写入：

  ```text
  data/<MSU_ID>/<MSU_ID>_region.bed
  ```

  示例：

  ```text
  data/LOC_Os01g15830/LOC_Os01g15830_region.bed
  ```

## 3. 从本地 GFF3 提取转录本 CDS

根据第 2 步得到的 Locus name，从本机 GFF3 文件提取该转录本 CDS：

```text
D:\AAA_codefile\nip_version7\all.gff3
```

处理要求：

1. 提取与 Locus name 对应的 CDS 行。
2. 记录正负链信息。
3. 将中间 CDS 行保存为临时文件：

   ```text
   gene_cds_temp.txt
   ```

4. 根据临时文件生成 POS 信息，格式类似：

   ```text
   Chr8:19161602-19161671
   Chr8:19160692-19161046
   ```

5. 保存为：

   ```text
   data/<MSU_ID>/<MSU_ID>_CDS
   ```

6. 删除临时文件 `gene_cds_temp.txt`。

## 4. 使用 pyfaidx 提取 CDS 核酸序列

使用 `pyfaidx` 替代 Linux 系统中的 `samtools faidx`。

基因组文件：

```text
D:\AAA_codefile\nip_version7\all.chrs.con
```

输入：

```text
data/<MSU_ID>/<MSU_ID>_CDS
```

输出：

```text
data/<MSU_ID>/<MSU_ID>_CDS_nucleotide
```

示例：

```text
data/LOC_Os01g15830/LOC_Os01g15830_CDS_nucleotide
```

## 关键输出

完成后，该基因目录至少应包含：

```text
protein.faa
<MSU_ID>_region.bed
<MSU_ID>_CDS
<MSU_ID>_CDS_nucleotide
```

