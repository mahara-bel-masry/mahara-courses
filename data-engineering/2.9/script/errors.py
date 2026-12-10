# the exception type this lab defines for a bad row
class BadRow(Exception):
    def __init__(self, reason, line_no, detail=''):
        super().__init__('%s (line %d)' % (reason, line_no))
        self.reason = reason
        self.line_no = line_no
        self.detail = detail
