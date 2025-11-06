#!/usr/bin/env python3

from runtest import TestBase

class TestCase(TestBase):
    def __init__(self):
        # Use existing 'hello' test program; we only assert the presence/shape
        # of the parallelism field, not its numeric value.
        TestBase.__init__(self, 'hello', """
# parallelism         : (avg)
""")

    def prerun(self, timeout):
        # Record a short run of t-hello to produce info metadata.
        import subprocess as sp
        self.subcmd = 'record'
        record_cmd = self.runcmd()
        f = open('/dev/null')
        sp.call(record_cmd.split(), stdout=f, stderr=f)
        f.close()
        return TestBase.TEST_SUCCESS

    def setup(self):
        self.subcmd = 'info'
        self.option = ''

    def sort(self, output):
        # Reduce dynamic output to a stable single line indicating the field exists.
        for ln in output.split('\n'):
            if ln.startswith('# parallelism'):
                return '# parallelism         : (avg)'
        return ''


