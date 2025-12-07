print("thanks to your use!!!")
#正式程序
def ask_gene(gene):
    while True:
        s = input(gene).upper().strip()
        if s in ('AA','Aa','aa'):
            return s
        print("please input AA,Aa,aa,try again")#避免输入错误
for i in range(5):
    the_first_generation1 = ask_gene("please input the first generation(like AA,Aa,aa)")
    the_first_generation2 = ask_gene("please input the first generation(like AA,Aa,aa)")

    gene1 = the_first_generation1[0]
    gene2 = the_first_generation1[1]
    gene3 = the_first_generation2[0]
    gene4 = the_first_generation2[1]

    group1 = sorted(gene1 + gene3)
    group2 = sorted(gene1 + gene4)
    group3 = sorted(gene2 + gene3)
    group4 = sorted(gene2 + gene4)

    the_second_generation1 = ''.join(group1)
    the_second_generation2 = ''.join(group2)
    the_second_generation3 = ''.join(group3)
    the_second_generation4 = ''.join(group4)

    print(the_second_generation1)
    print(the_second_generation2)
    print(the_second_generation3)
    print(the_second_generation4)

    the_first_generation_of_hybrid_gene = ask_gene("please input the first generation of gene,likeAA,Aa,aa")
    offspring_gene_selection = input("please input offspring gene selection,like1(the second generation1),2(the second generation2),3(the second generation1),4(the second generation4)")
    def gene2(offspring_gene_selection):
          while True:
            a = input(offspring_gene_selection)
            if a ==  offspring_gene_selection.isdigit() and offspring_gene_selection in ('1','2','3','4'):
                print("input1,2,3,4,try again")
                return a
    if offspring_gene_selection == 1:
        the_second_group1 = sorted(the_second_generation1[0] + the_first_generation_of_hybrid_gene[0])
        the_second_group2 = sorted(the_second_generation1[1] + the_first_generation_of_hybrid_gene[0])
        the_second_group3 = sorted(the_second_generation1[0] + the_first_generation_of_hybrid_gene[1])
        the_second_group4 = sorted(the_second_generation1[1] + the_first_generation_of_hybrid_gene[1])
        the_second_group1 = ''.join(the_second_group1)
        the_second_group2 = ''.join(the_second_group2)
        the_second_group3 = ''.join(the_second_group3)
        the_second_group4 = ''.join(the_second_group4)
        print(the_second_group1)
        print(the_second_group2)
        print(the_second_group3)
        print(the_second_group4)

    if offspring_gene_selection == 2:
        the_second_group1 = sorted(the_second_generation2[0] + the_first_generation_of_hybrid_gene[0])
        the_second_group2 = sorted(the_second_generation2[1] + the_first_generation_of_hybrid_gene[0])
        the_second_group3 = sorted(the_second_generation2[0] + the_first_generation_of_hybrid_gene[1])
        the_second_group4 = sorted(the_second_generation2[1] + the_first_generation_of_hybrid_gene[1])
        the_second_group1 = ''.join(the_second_group1)
        the_second_group2 = ''.join(the_second_group2)
        the_second_group3 = ''.join(the_second_group3)
        the_second_group4 = ''.join(the_second_group4)
        print(the_second_group1)
        print(the_second_group2)
        print(the_second_group3)
        print(the_second_group4)

    if offspring_gene_selection == 3:
        the_second_group1 = sorted(the_second_generation3[0] + the_first_generation_of_hybrid_gene[0])
        the_second_group2 = sorted(the_second_generation3[1] + the_first_generation_of_hybrid_gene[0])
        the_second_group3 = sorted(the_second_generation3[0] + the_first_generation_of_hybrid_gene[1])
        the_second_group4 = sorted(the_second_generation3[1] + the_first_generation_of_hybrid_gene[1])
        the_second_group1 = ''.join(the_second_group1)
        the_second_group2 = ''.join(the_second_group2)
        the_second_group3 = ''.join(the_second_group3)
        the_second_group4 = ''.join(the_second_group4)
        print(the_second_group1)
        print(the_second_group2)
        print(the_second_group3)
        print(the_second_group4)

    if offspring_gene_selection == 4:
        the_second_group1 = sorted(the_second_generation4[0] + the_first_generation_of_hybrid_gene[0])
        the_second_group2 = sorted(the_second_generation4[1] + the_first_generation_of_hybrid_gene[0])
        the_second_group3 = sorted(the_second_generation4[0] + the_first_generation_of_hybrid_gene[1])
        the_second_group4 = sorted(the_second_generation4[1] + the_first_generation_of_hybrid_gene[1])
        the_second_group1 = ''.join(the_second_group1)
        the_second_group2 = ''.join(the_second_group2)
        the_second_group3 = ''.join(the_second_group3)
        the_second_group4 = ''.join(the_second_group4)
        print(the_second_group1)
        print(the_second_group2)
        print(the_second_group3)
        print(the_second_group4)
