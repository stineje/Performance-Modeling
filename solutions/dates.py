"""Python adaptation of Dates.java and the debugger exercise."""
from argparse import ArgumentParser
from datetime import date


def days_between(first_month, first_day, later_month, later_day, year=2001):
    first=date(year,first_month,first_day)
    later=date(year,later_month,later_day)
    return (later-first).days


def main():
    parser=ArgumentParser()
    parser.add_argument("month",type=int)
    parser.add_argument("day",type=int)
    parser.add_argument("later_month",type=int)
    parser.add_argument("later_day",type=int)
    parser.add_argument("--year",type=int,default=2001)
    args=parser.parse_args()
    print(days_between(args.month,args.day,args.later_month,args.later_day,args.year))

if __name__ == "__main__": main()
