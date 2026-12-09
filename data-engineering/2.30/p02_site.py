from common import versions, rule, serve
versions()
rule("a real HTTP server on this machine, no internet")
httpd, base = serve()
print("base url", base)
print("port", httpd.server_address[1])
print("handler", type(httpd).__name__)
