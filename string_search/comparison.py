from boyer_moor import boyer_moore_search
from kmp import kmp_search
from robin_carp import rabin_karp_search
import timeit


""" Comparing 3 search algoritms based on article1 and article2.
Pattern 1 to compare in Article 1: "98 копійок монетами номіналом 1"
Pattern 2 to compare in Article 1: "цей текст там не існує"

Pattern 1 to compare in Article 2: "максимальна кількість вподобань 1536."
Pattern 2 to compare in Article 2: "цей текст там не існує"

"""

def calc_time(func,article,pattern):
    start=timeit.default_timer()
    func(article,pattern)
    final=timeit.default_timer() - start
    return final


def main():
    pattern_1="98 копійок монетами номіналом 1"
    pattern_2="цей текст там не існує"
    pattern_3="максимальна кількість вподобань 1536."
    search_funcs=[kmp_search, boyer_moore_search, rabin_karp_search]
    articles=[
        open("string_search/article1.txt", encoding="utf-8").read(), 
        open("string_search/article2.txt", encoding="utf-8").read()
        ]
    results_art1, results_art2={}, {}
    # for article_1
    print("ARTICLE 1 ----------------------------------------")
    for func in search_funcs:
        results_art1[func.__name__]=(calc_time(func,articles[0], pattern_1), calc_time(func, articles[0], pattern_2))
        print(f"Time of search of '{func.__name__}' algoritm for pattern '{pattern_1}' (which exists) is: {round(results_art1[func.__name__][0],5)}sec")
        print(f"Time of search of '{func.__name__}' algoritm for pattern '{pattern_2}' (which does not exist) is: {round(results_art1[func.__name__][1],5)}sec")

    # for article_2
    print("ARTICLE 2 ----------------------------------------")
    for func in search_funcs:
        results_art2[func.__name__]=(calc_time(func,articles[1], pattern_3), calc_time(func,articles[1], pattern_2))
        print(f"Time of search of '{func.__name__}' algoritm for pattern '{pattern_3}' (which exists) is: {round(results_art2[func.__name__][0],5)}sec")
        print(f"Time of search of '{func.__name__}' algoritm for pattern '{pattern_2}' (which does not exist) is: {round(results_art2[func.__name__][0],5)}sec")

    # comparison and choosing best algoritm
    print("CONCLUSIONS ----------------------------------------")
    print(f"Best algoritm for Article 1 in finding existing pattern: {min(results_art1, key=lambda k: results_art1[k][0]) }")
    print(f"Best algoritm for Article 1 in finding not-existing pattern: {min(results_art1, key=lambda k: results_art1[k][1])}")
    print(f"Best algoritm for Article 2 in finding existing pattern: {min(results_art2, key=lambda k: results_art2[k][0])}")
    print(f"Best algoritm for Article 2 in finding not-existing pattern: {min(results_art2, key=lambda k: results_art2[k][1])}")

if __name__=="__main__":
    main()
    
