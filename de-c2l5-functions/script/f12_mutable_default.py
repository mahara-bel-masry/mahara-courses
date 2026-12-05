def add_reason(reason, log=[]):
    log.append(reason)
    return log

print(add_reason("empty city"))
print(add_reason("not a number"))
print(add_reason("qty not positive"))

def add_reason_fixed(reason, log=None):
    if log is None:
        log = []
    log.append(reason)
    return log

print(add_reason_fixed("empty city"))
print(add_reason_fixed("not a number"))
