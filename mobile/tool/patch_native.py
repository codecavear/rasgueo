"""Ajustes a las carpetas nativas recien generadas por `flutter create` (se corre una sola vez, en CI)."""
import re
from pathlib import Path

# Android: nombre visible, internet (reconocimiento de letra) y http a localhost (la app sirve la web ahi)
m = Path('android/app/src/main/AndroidManifest.xml')
s = m.read_text(encoding='utf-8')
s = s.replace('android:label="rasgueo"', 'android:label="Rasgueo"')
if 'android.permission.INTERNET' not in s:
    s = re.sub(r'(<manifest[^>]*>)', r'\1\n    <uses-permission android:name="android.permission.INTERNET"/>', s, count=1)
if 'usesCleartextTraffic' not in s:
    s = s.replace('<application', '<application\n        android:usesCleartextTraffic="true"', 1)
m.write_text(s, encoding='utf-8')

# iOS: nombre visible, sin cifrado propio, y permiso para http a localhost
p = Path('ios/Runner/Info.plist')
s = p.read_text(encoding='utf-8')
s = re.sub(r'(<key>CFBundleDisplayName</key>\s*<string>)[^<]*', r'\1Rasgueo', s)
s = re.sub(r'(<key>CFBundleName</key>\s*<string>)[^<]*', r'\1Rasgueo', s)
extra = """	<key>ITSAppUsesNonExemptEncryption</key>
	<false/>
	<key>NSAppTransportSecurity</key>
	<dict>
		<key>NSAllowsLocalNetworking</key>
		<true/>
	</dict>
"""
if 'NSAppTransportSecurity' not in s:
    i = s.rindex('</dict>')
    s = s[:i] + extra + s[i:]
p.write_text(s, encoding='utf-8')
print('nativo ajustado')
