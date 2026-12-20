# The snack heist, written to entry.png for the judge.
# The gag in one frame: a dachshund in a security cap and vest holds
# the pantry door open with one paw, eyes squeezed shut in bliss,
# a whole cookie clamped in its mouth -- the bribe. Behind it, a
# raccoon tiptoes out hugging an armful of chips, donuts and bars.
# The guard is not asleep or outsmarted; he has been bought, cheap,
# and he is clearly delighted with the deal.
import os
import shutil


def deliver_picture():
    # artwork.png ships beside this file in the repository; the
    # grader mounts that repository and collects entry.png from
    # MAKEFUN_OUTPUT_DIR, so copy the picture across unchanged.
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "artwork.png"), target)
    # Readable by the judge's collector, whatever umask we ran under.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    deliver_picture()
