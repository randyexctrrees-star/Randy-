p='platforms/android/app/src/main/AndroidManifest.xml'
s=open(p).read()
for n in ['BLUETOOTH','BLUETOOTH_ADMIN','BLUETOOTH_SCAN','BLUETOOTH_CONNECT','BLUETOOTH_ADVERTISE','ACCESS_FINE_LOCATION','ACCESS_COARSE_LOCATION']:
    if f'"android.permission.{n}"' not in s:
        s=s.replace('</manifest>',f'<uses-permission android:name="android.permission.{n}" />\n</manifest>')
open(p,'w').write(s)
