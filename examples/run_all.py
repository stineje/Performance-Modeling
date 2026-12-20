"""Run all lecture examples and the assignment solution."""
from examples import (formulas,lecture01_intro,lecture02_measures,lecture03_laws,lecture04_little,
                      lecture06_mva,lecture08_random_variables,lecture09_measures,
                      lecture10_special,lecture12_workload,lecture13_tcp)
from solutions import assignment05


def main():
    for example in (formulas,lecture01_intro,lecture02_measures,lecture03_laws,lecture04_little,
                    lecture06_mva,lecture08_random_variables,lecture09_measures,
                    lecture10_special,lecture12_workload,lecture13_tcp,assignment05):
        print("\n",example.__doc__)
        example.run()

if __name__ == "__main__": main()
