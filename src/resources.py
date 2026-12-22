"""Monotonic wall-time + peak RSS stage journal for the local pipeline."""
import json
import os
import threading
import time

import psutil


class ResourceJournal:
    def __init__(self):
        self.records = {}
        self._lock = threading.Lock()

    def stage(self, name):
        journal = self

        class Context:
            def __enter__(self):
                self.t0 = time.perf_counter()
                self.peak = psutil.Process().memory_info().rss
                self.stop = threading.Event()
                self.thread = threading.Thread(target=self._poll, daemon=True)
                self.thread.start()
                return self

            def _poll(self):
                parent = psutil.Process()
                while not self.stop.is_set():
                    try:
                        rss = parent.memory_info().rss
                        for child in parent.children(recursive=True):
                            try:
                                rss += child.memory_info().rss
                            except (psutil.NoSuchProcess, psutil.AccessDenied):
                                pass
                        self.peak = max(self.peak, rss)
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                    self.stop.wait(0.5)

            def __exit__(self, *exc):
                self.stop.set()
                self.thread.join(timeout=2)
                elapsed = time.perf_counter()-self.t0
                with journal._lock:
                    journal.records[name] = {
                        'wall_s': round(elapsed, 2),
                        'peak_rss_gb': round(self.peak/1024**3, 3),
                    }
                return False
        return Context()

    def write(self, report, path='reports/resource_usage.json'):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.records, f, indent=2)
        if report is not None:
            report.writeln('\n## Resource Usage — Peak\n')
            report.writeln('| Stage | Wall time (s) | Peak process-tree RSS (GiB) |')
            report.writeln('|---|---:|---:|')
            for name, r in self.records.items():
                report.writeln(f"| {name} | {r['wall_s']:.2f} | {r['peak_rss_gb']:.3f} |")
            report.writeln('')
