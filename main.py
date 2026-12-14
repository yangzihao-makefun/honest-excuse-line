import os

# The Honest Excuse entry.
# The excuse that might actually work: no traffic, no
# emergency, just the recognisable shape of a working
# week -- Monday's confident estimate, Tuesday's quiet
# avoidance, and Wednesday's discovery that the estimate
# was the only finished part. Honest enough to disarm,
# specific enough to be funny.
# Revision: tightened after a first read -- "learning"
# instead of "discovering", so Wednesday lands faster
# and the boss hears the confession before the punchline.
LINE = (
    "Sorry \u2014 I spent Monday estimating it, Tuesday avoiding it, "
    "and Wednesday learning the estimate was the only part "
    "I'd actually finished."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
