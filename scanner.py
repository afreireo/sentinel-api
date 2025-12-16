import requests
import ssl
import socket
from urllib.parse import urlparse
import whois 

class SecurityScanner:
    def __init__(self, url):
        # Asegurar esquema
        if not url.startswith("http"):
            self.url = f"https://{url}"
        else:
            self.url = url
        self.domain = urlparse(self.url).netloc

    def check_headers(self):
        """Analiza cabeceras de seguridad HTTP"""
        try:
            # Definimos cabeceras para parecer un humano
            fake_browser_headers = {
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }

            response = requests.get(self.url, headers=fake_browser_headers, timeout=5, allow_redirects=True)
            headers = response.headers
            
            # Cabeceras críticas y su peso en el puntaje
            security_headers = {
                "Strict-Transport-Security": 20,
                "Content-Security-Policy": 25,
                "X-Frame-Options": 15,
                "X-Content-Type-Options": 15,
                "Referrer-Policy": 10,
                "Permissions-Policy": 15
            }

            results = {}
            score = 0
            max_score = sum(security_headers.values())
            missing = []

            for header, weight in security_headers.items():
                if header in headers:
                    results[header] = True
                    score += weight
                else:
                    results[header] = False
                    missing.append(header)

            # Normalizar a 100
            final_grade = "F"
            if score >= 90: final_grade = "A+"
            elif score >= 80: final_grade = "A"
            elif score >= 60: final_grade = "B"
            elif score >= 40: final_grade = "C"

            return {
                "grade": final_grade,
                "score": score,
                "headers_present": results,
                "missing": missing
            }
        except Exception as e:
            return {"error": str(e)}

    def check_ssl(self):
        """Analiza el certificado SSL sin librerías externas pesadas"""
        try:
            ctx = ssl.create_default_context()
            with ctx.wrap_socket(socket.socket(), server_hostname=self.domain) as s:
                s.settimeout(5)
                s.connect((self.domain, 443))
                cert = s.getpeercert()
                
                return {
                    "valid": True,
                    "issuer": dict(x[0] for x in cert['issuer']),
                    "expires": cert['notAfter'],
                    "version": cert['version']
                }
        except Exception as e:
            return {"valid": False, "error": str(e)}

    def quick_scan(self):
        """Ejecuta todo"""
        return {
            "target": self.url,
            "headers_analysis": self.check_headers(),
            "ssl_analysis": self.check_ssl()
        }
