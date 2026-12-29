#!/bin/bash
#SBATCH -p debug
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 24
#SBATCH --mem=48G
#SBATCH -A EGITIM_HESABI
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=your.email@example.org
#SBATCH -J nf_rnaseq
#SBATCH -o /arf/scratch/%u/logs/%x_%j.log
#SBATCH -t 04:00:00

set -euo pipefail

module load lib/java/jdk-17
export PATH="$HOME/bin:$PATH"
# Use the legacy parser for the pinned RNA-seq revision.
export NXF_SYNTAX_PARSER=v1

cd /arf/scratch/$USER
export NXF_HOME="/arf/scratch/$USER/.nextflow"
mkdir -p "$NXF_HOME"

export TMPDIR="/arf/scratch/$USER/tmp_${SLURM_JOB_ID}"
mkdir -p "$TMPDIR"
chmod 1777 "$TMPDIR"
export TMP="$TMPDIR"
export TEMP="$TMPDIR"
export NXF_TEMP="$TMPDIR"

export APPTAINER_TMPDIR="${TMPDIR}/apptainer_tmp"
export APPTAINER_CACHEDIR="/arf/scratch/$USER/apptainer_store"
mkdir -p "$APPTAINER_TMPDIR" "$APPTAINER_CACHEDIR"

WORKDIR="/arf/scratch/$USER/nf_work_rnaseq_GSE117415"
mkdir -p "$WORKDIR"

nextflow run nf-core/rnaseq \
  -r 3816d48abd \
  --input /arf/home/$USER/isim_soyisim/gen_hizalama/fetchngs_GSE117415/samplesheet/samplesheet.csv \
  --outdir /arf/home/$USER/isim_soyisim/gen_hizalama/rnaseq_GSE117415 \
  --genome hg38 \
  --aligner hisat2 \
  --featurecounts \
  --featurecounts_group_type gene_id \
  -profile apptainer \
  -c /arf/home/$USER/isim_soyisim/gen_hizalama/run_rnaseq.config \
  -work-dir "$WORKDIR" \
  -resume
