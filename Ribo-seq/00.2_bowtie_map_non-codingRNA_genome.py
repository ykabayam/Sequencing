configfile: 'config_MEF_Ribo_2025_Oct_mm39.yaml'
#bowtie = "/usr/local/Cellar/bowtie/1.2.1.1/bin/bowtie"

rule all:
  input:
  	expand("out_bowtie/mapped/noncodingRNA_{sample}.sam", sample = config["samples"]),
  	expand("out_bowtie/mapped/log_noncodingRNA_MEF{sample}.txt", sample = config["samples"]),
  	expand("out_bowtie/mapped/log_mm39_MEF{sample}.txt", sample = config["samples"]),
  	expand("out_bowtie/mapped/mm39_unique_MEF{sample}_sorted.bam", sample = config["samples"])
  	
rule map_ncRNA:
  input:
    "cutadapt/MEF{sample}_trim.fastq.gz"
  output:
    ncRNA = "out_bowtie/mapped/noncodingRNA_{sample}.sam",
    unmapped = temp("out_bowtie/unmapped/unmmaped_ncRNA_{sample}.fastq"),
    log = "out_bowtie/mapped/log_noncodingRNA_MEF{sample}.txt"
  params:
    ncRNA = config["ncRNA"]
  shell:
    """
    bowtie -v 0 -q --un {output.unmapped} --no-unal -x {params.ncRNA} {input} {output.ncRNA} 2> {output.log}
    """

rule map_genome_unique:
  input:
    "out_bowtie/unmapped/unmmaped_ncRNA_{sample}.fastq"
  output:
    mm39 = temp("out_bowtie/mapped/mm39_unique_MEF{sample}.sam"),
    log = "out_bowtie/mapped/log_mm39_MEF{sample}.txt"
  params:
    genome = config["genome"]
  shell:
    """
    bowtie -v 1 -m 1 -a --best --strata -S -q --no-unal -x {params.genome} {input} {output.mm39} 2> {output.log}
    """

rule sam2bam_sort:
  input:
    "out_bowtie/mapped/mm39_unique_MEF{sample}.sam"

  output:
    "out_bowtie/mapped/mm39_unique_MEF{sample}_sorted.bam"

  shell:
    "samtools sort {input} -O BAM -o {output}"
