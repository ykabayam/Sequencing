configfile: 'config_MEF_Ribo_2025_Oct_mm39.yaml'
#bowtie = "/usr/local/Cellar/bowtie/1.2.1.1/bin/bowtie"

rule all:
  input:
  	expand("featureCount/count_CDS_RPF_MEF{sample}.txt", sample = config["samples"])

  	
# rule annotation:
#   input:
#     "out_bowtie/mapped/mm10_unique_MEF{sample}_sorted.bam"
#   output:
#     CDS = "featureCount/count_CDS_RPF_MEF{sample}.txt" 
#   shell:
#     """
#     featureCounts -T 2 -t CDS -g gene_id -s 0 -Q 20 -a /datastore/home/ykabayam/RNAseq/gencode.vM25.annotation.gtf.gz -o {output.CDS} {input} > {output.log}
#     """

rule annotation:
  input:
    "out_bowtie/mapped/mm39_unique_MEF{sample}_sorted.bam"
  output:
    CDS = "featureCount/count_CDS_RPF_MEF{sample}.txt"
  shell:
    """
    featureCounts -T 2 -t CDS -g gene_id -s 1 -Q 20 -a /datastore/home/ykabayam/RNAseq/Mus_musculus.GRCm39.115_chr.fixed.gtf.gz -o {output.CDS} {input} > {output.log}
    """
