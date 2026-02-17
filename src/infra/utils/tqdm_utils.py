from tqdm import tqdm as console_tqdm
from tqdm.notebook import tqdm as notebook_tqdm


def make_tqdm_iter(progress_mode=None, *range_args, **range_kwargs):
    base_range = range(*range_args, **range_kwargs)
    match progress_mode:
        case 'notebook':
            return notebook_tqdm(base_range)
        case 'console':
            return console_tqdm(base_range)
        case _:
            return base_range
