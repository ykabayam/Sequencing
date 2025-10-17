configfile: 'config_DF1_RS.yaml'
cutadapt = "/library/software/bin/cutadapt" #@server, version
hisat2 = "/library/software/bin/hisat2" #@server, version 2.2.1
htseqcount = "/library/software/bin/htseq-count" #@server, version 2.0.1
#samtools @server, version 1.11

rule all:
  input:
    expand("hisat2/mm39_{sample}_srted.bam", sample = config["samples"]),
    expand("hisat2/mm39_count_RS{sample}_reverse.txt", sample = config["samples"])

rule remove_adaptor:
  input:
    fastq = "fastq/HVNFTBGXJ_RNAseq_ADP_21s003854-1-1_van-de-Lagemaat_lane1adp{sample}_sequence.txt.gz"
  output:
    temp("{sample}_trimmed.txt.gz")
  shell:
    """
    cutadapt -a AGATCGGAAGAGCACACGTCTGAACTCCAGTCA -m 50 -o {output} {input.fastq}
    """

rule hisat2:
  input:
    fastq = "{sample}_trimmed.txt.gz"
  output:
    temp("hisat2/{sample}.sam")
  shell:
    "{hisat2} --thread 4 --qc-filter -x /datastore/home/ykabayam/tools/Mus_musculus/UCSC_mm39/mm39_genome -U {input} -S {output}"

rule sam2bam_sort:
  input:
    "hisat2/{sample}.sam"
  output:
    "hisat2/mm39_{sample}_srted.bam"
  shell:
    """
    samtools sort {input} -O BAM -o {output}
    """

rule htseq:
  input:
    "hisat2/mm39_{sample}_srted.bam"
  output:
    "hisat2/mm39_count_RS{sample}_reverse.txt"
  shell:
  	"{htseqcount} -f bam --stranded=reverse {input} /datastore/home/ykabayam/RNAseq/Mus_musculus.GRCm39.115_chr.fixed.gtf.gz > {output}"
