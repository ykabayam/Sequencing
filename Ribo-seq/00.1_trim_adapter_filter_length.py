configfile: 'config_MEF_Ribo_2025_Oct_mm39.yaml'
#cutadapt = "/usr/local/bin/cutadapt" use server
#This pipeline is for following:
#Remove adapters
#Remove shorter reads (< 25 nt) and longer reads (>36 nt)

rule all:
  input:
     expand("cutadapt/MEF{sample}_trim.fastq.gz", sample = config["samples"]),
     expand("cutadapt/cutadapt_MEF{sample}_log.txt", sample = config["samples"])

rule remove_adaptor:
  input:
    fastq = "fastq/HW3CMBGXJ_sRNA_DOC_21s003856-1-1_van-de-Lagemaat_lane1ribo{sample}NEB_sequence.txt.gz"

  output:
    trim = "cutadapt/MEF{sample}_trim.fastq.gz",
    log = "cutadapt/cutadapt_MEF{sample}_log.txt"
     
  shell:
    """
    cutadapt \
  -a AGATCGGAAGAGCACACGTCTGAACTCCAGTCAC \
  -m 25 -M 36 \
  -q 20 \
  --nextseq-trim 20 \
  -o {output.trim} \
  {input.fastq} > {output.log}
    """

