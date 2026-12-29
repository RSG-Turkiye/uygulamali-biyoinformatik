#!/bin/bash
#SBATCH -p debug
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 24
#SBATCH --mem=48G
#SBATCH -A EGITIM_HESABI
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=your.email@example.org
#SBATCH -J nf_fetch
#SBATCH -o /arf/scratch/%u/logs/%x_%j.log
#SBATCH -t 04:00:00

set -euo pipefail

module load lib/java/jdk-17
export PATH="$HOME/bin:$PATH"
# fetchngs 1.12.0 uses legacy Groovy syntax in nextflow.config.
export NXF_SYNTAX_PARSER=v1

export NXF_HOME="/arf/scratch/$USER/.nextflow"
export NXF_WORK="/arf/scratch/$USER/nf_work_${SLURM_JOB_ID}"
export NXF_APPTAINER_CACHEDIR="/arf/scratch/$USER/apptainer_cache"
export APPTAINER_CACHEDIR="$NXF_APPTAINER_CACHEDIR"
export APPTAINER_TMPDIR="/arf/scratch/$USER/apptainer_tmp_${SLURM_JOB_ID}"
export TMPDIR="/arf/scratch/$USER/tmp_${SLURM_JOB_ID}"
mkdir -p "$NXF_HOME" "$NXF_WORK" "$NXF_APPTAINER_CACHEDIR" "$APPTAINER_TMPDIR" "$TMPDIR"

nextflow run nf-core/fetchngs \
    -r 1.12.0 \
    --input /arf/home/$USER/isim_soyisim/gen_hizalama/input/sample_sra.csv \
    --outdir /arf/home/$USER/isim_soyisim/gen_hizalama/fetchngs_GSE117415 \
    --nf_core_pipeline rnaseq \
    -process.executor local \
    --download_method sratools \
    -profile apptainer \
    -c /arf/home/$USER/isim_soyisim/gen_hizalama/run_fetch.config \
    -resume
