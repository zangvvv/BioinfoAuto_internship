#!/usr/bin/env python
"""
Local helper for get_gene_data.

This script covers workflow steps 3 and 4:
1. Extract CDS rows for a transcript locus name from all.gff3.
2. Write <MSU_ID>_CDS positions.
3. Use pyfaidx to extract nucleotide sequences from all.chrs.con.

It intentionally does not scrape the Rice Genome Annotation Project page.
Provide the locus name after confirming it from the website.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepare CDS position and nucleotide files for a rice MSU gene.")
    parser.add_argument("--msu-id", required=True, help="MSU gene ID, e.g. LOC_Os08g31030")
    parser.add_argument("--locus-name", required=True, help="Transcript locus name, e.g. LOC_Os08g31030.1")
    parser.add_argument("--gff3", default=r"D:\AAA_codefile\nip_version7\all.gff3", help="MSU7 all.gff3 path")
    parser.add_argument("--genome", default=r"D:\AAA_codefile\nip_version7\all.chrs.con", help="MSU7 genome FASTA path")
    parser.add_argument("--out-dir", required=True, help="Output directory for this gene")
    return parser.parse_args()


def extract_cds_rows(gff3: Path, locus_name: str) -> tuple[list[str], str]:
    rows: list[str] = []
    strand = ""
    with gff3.open("r", encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 9:
                continue
            if parts[2] != "CDS":
                continue
            attrs = parts[8]
            if locus_name in attrs:
                rows.append(line.rstrip("\n"))
                strand = parts[6]
    if not rows:
        raise SystemExit(f"No CDS rows found for locus name: {locus_name}")
    return rows, strand


def write_cds_positions(rows: list[str], out_file: Path) -> list[str]:
    positions: list[str] = []
    for row in rows:
        parts = row.split("\t")
        chrom, start, end = parts[0], parts[3], parts[4]
        positions.append(f"{chrom}:{start}-{end}")
    out_file.write_text("\n".join(positions) + "\n", encoding="utf-8")
    return positions


def extract_fasta_with_pyfaidx(genome: Path, positions: list[str], out_file: Path) -> None:
    try:
        from pyfaidx import Fasta
    except ImportError as exc:
        raise SystemExit("pyfaidx is required. Install it with: pip install pyfaidx") from exc

    fasta = Fasta(str(genome), rebuild=False)
    chunks: list[str] = []
    for pos in positions:
        chrom, region = pos.split(":", 1)
        start_s, end_s = region.split("-", 1)
        start, end = int(start_s), int(end_s)
        seq = fasta[chrom][start - 1:end]
        chunks.append(f">{pos}")
        chunks.append(str(seq).upper())
    out_file.write_text("\n".join(chunks) + "\n", encoding="utf-8")


def main() -> None:
    args = parse_args()
    gff3 = Path(args.gff3)
    genome = Path(args.genome)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if not gff3.exists():
        raise SystemExit(f"GFF3 file not found: {gff3}")
    if not genome.exists():
        raise SystemExit(f"Genome FASTA file not found: {genome}")

    temp_file = out_dir / "gene_cds_temp.txt"
    cds_file = out_dir / f"{args.msu_id}_CDS"
    nucleotide_file = out_dir / f"{args.msu_id}_CDS_nucleotide"

    rows, strand = extract_cds_rows(gff3, args.locus_name)
    temp_file.write_text("\n".join(rows) + "\n", encoding="utf-8")
    try:
        positions = write_cds_positions(rows, cds_file)
        extract_fasta_with_pyfaidx(genome, positions, nucleotide_file)
    finally:
        if temp_file.exists():
            temp_file.unlink()

    print(f"MSU_ID: {args.msu_id}")
    print(f"Locus name: {args.locus_name}")
    print(f"Strand: {strand}")
    print(f"CDS positions: {cds_file}")
    print(f"CDS nucleotide FASTA: {nucleotide_file}")


if __name__ == "__main__":
    main()

