import verbs
import tenses
from random import choice

def run():
    result = choice(tenses.tenses)
    print ("Using tense: %s" %result)
    for verb in verbs.verbs:
        print (get_tense_of_verb(verb))



if __name__ == '__main__':
    run()