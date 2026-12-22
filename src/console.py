"""Shared console UI primitives: section headers, spinner steps, warning interception.

Extracted from dataset_generation so cross_validation, gap_detection and test
scripts can use the console without importing the evaluator module.
"""
import sys
import time
import threading
import warnings

import numpy as np
from tqdm.auto import tqdm


def _safe_print(s):
    if not isinstance(s, str):
        return s
    return (s.replace('\u03b5', 'e').replace('\u03c3', 'sigma').replace('\u03c1', 'rho')
              .replace('\u03bc', 'mu').replace('\u0394', 'Delta').replace('\u2103', 'degC'))


def _print_section(section_num, section_name):
    """Print section header."""
    tqdm.write("=" * 60)
    tqdm.write(f"SECTION {section_num}: {section_name}")
    tqdm.write("=" * 60)


class ConsoleStep:
    def __init__(self, message, progress_message=None, show_spinner=True):
        self.message = message  # completion message
        self.progress_message = progress_message or message  # message during progress
        self.done = False
        self.show_spinner = show_spinner
        self.spinner = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        self.thread = None
        self.tqdm_bar = None
        self.start_time = None

    def __enter__(self):
        if self.show_spinner:
            self.thread = threading.Thread(target=self._animate)
            self.thread.daemon = True
            self.thread.start()
            self.start_time = time.time()
            time.sleep(0)  # Yield GIL to let animation thread render first frame
        return self

    def set_tqdm_bar(self, bar):
        """Set tqdm bar to integrate spinner with progress display."""
        self.tqdm_bar = bar

    def _animate(self):
        i = 0
        while not self.done:
            bar = self.tqdm_bar
            # Bars may set a `phase_label` attribute to describe the current
            # sub-phase (zeroing, penalty aggregation, report writing, …);
            # it takes precedence over the step's default message.
            msg = getattr(bar, 'phase_label', None) or self.progress_message
            # A closed/disabled tqdm bar silently ignores set_description —
            # without this fallback, all work between pbar.close() and the
            # step's end (report writing, result assembly, …) renders as
            # total silence: the bar line is gone and the spinner is a no-op.
            if bar is not None and not getattr(bar, 'disable', False):
                # Update tqdm description with spinner prefix
                try:
                    bar.set_description(f"[{self.spinner[i]}] {msg}")
                except:
                    pass
            else:
                sys.stdout.write(
                    f"\r\033[K\033[33m{self.spinner[i]}\033[0m {msg}")
                sys.stdout.flush()
            i = (i + 1) % len(self.spinner)
            time.sleep(0.08)

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Ensure spinner is visible for at least one animation frame (~100ms)
        # so that fast-completing steps still show the loading indicator
        if self.start_time is not None:
            elapsed = time.time() - self.start_time
            min_duration = 0.1  # 100ms minimum display
            if elapsed < min_duration:
                time.sleep(min_duration - elapsed)

        self.done = True
        if self.thread:
            self.thread.join()
        # Clear the line and print completion message
        if exc_type is not None:
            sys.stdout.write(f"\r\033[K\033[31m ✗  {self.message}\033[0m\n")
        else:
            sys.stdout.write(f"\r\033[K\033[32m ✓  {self.message}\033[0m\n")
        sys.stdout.flush()


class WarningInterceptor:
    """Intercept warnings and pause for user confirmation."""
    def __init__(self):
        self.warnings = []
        self._original_showwarning = None
        self._original_filters = None
        self._original_np_errstate = None

    def __enter__(self):
        # Intercept Python warnings
        self._original_showwarning = warnings.showwarning
        self._original_filters = warnings.filters.copy()
        warnings.showwarning = self._custom_showwarning
        warnings.simplefilter('always')

        # Suppress numpy warnings during normal operation
        # (they're handled explicitly in functions like log_mean)
        self._original_np_errstate = np.geterr()
        np.seterr(all='ignore')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        warnings.showwarning = self._original_showwarning
        warnings.filters[:] = self._original_filters
        if self._original_np_errstate:
            np.seterr(**self._original_np_errstate)

    def _custom_showwarning(self, message, category, filename, lineno, file=None, line=None):
        """Custom warning handler that immediately pauses for user confirmation."""
        # Store warning info
        warning_info = {
            'message': str(message),
            'category': category.__name__,
            'filename': filename,
            'lineno': lineno
        }

        # Clear line and print warning
        print("\n" + "=" * 60, flush=True)
        print("⚠️  WARNING DETECTED", flush=True)
        print("=" * 60, flush=True)
        print(f"\n  Type: {warning_info['category']}", flush=True)
        print(f"  Location: {warning_info['filename']}:{warning_info['lineno']}", flush=True)
        print(f"  Message: {warning_info['message']}", flush=True)
        print("\n" + "-" * 60, flush=True)

        response = input("Ignore and proceed? [Y/n]: ").strip().lower()

        if response == 'n':
            print("Aborted by user.", flush=True)
            sys.exit(1)

        print("=" * 60 + "\n", flush=True)
