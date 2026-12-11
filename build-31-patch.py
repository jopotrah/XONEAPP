import pathlib, json, hashlib, subprocess, sys
from pathlib import Path
assert hashlib.sha256(Path('app/debug.keystore').read_bytes()).hexdigest()=='eedca03265deea7a1dd741991ee7eca19396a760b15ff0bfc67136ff154fb9aa', 'Signing key differs'
expected={
'app/build.gradle.kts':'79ca9da14757efcf7e4d0ede7f83aaa8862721eac3c3ea66d8d5cba4a3e354a2',
'app/src/main/assets/material-dashboard.css':'a43dfb7b5ef377219da7d5dfd77c80368884d5cd933ef4e0b8b1a7fb58bce732',
'app/src/main/assets/material-dashboard.js':'72c6423647db97bc05f9ae5f5e1dfa53b97b0ddea1748da75f7e190b33bf2319',
'app/src/main/assets/shift_widget_app.html':'a85b0d33c0d4c65bd90ea7c49f606e43ece943d177df9bf25b39c5ecf70730fa',
'app/src/main/java/com/dmitry/shifts/CalendarWidgetProvider.kt':'10e3440e6b3f5693ba15e3a589a776e38bc80732737a145f92304b8a89e4cced',
'app/src/main/java/com/dmitry/shifts/MainActivity.kt':'f87fdc82502afa01c644de007e3d5759a8cf2dfc81900f4087d425007e1fda62',
'app/src/main/java/com/dmitry/shifts/MiniWidgetProvider.kt':'bdc388078253447aef58223dd5c2e088a8aea8932108b68d6ec075f460f02509',
'app/src/main/java/com/dmitry/shifts/ShiftWidgetProvider.kt':'e17c522d4c2c99c8f22c9466a2bddf42cdfcc4ea22417da5f6268950c5602ea7',
'app/src/main/java/com/dmitry/shifts/WidgetModules.kt':'959542f71fd0e7100268b888b651fdb1f029ae477818f45cf3cb7f9381503b76'}
for name in ['native','css','js','html']:
    for path,edits in json.loads(Path('build-31-'+name+'.json').read_text()).items():
        p=Path(path)
        s=p.read_bytes().decode('utf-8')
        for a,b,v in reversed(edits):
            s=s[:a]+v+s[b:]
        data=s.encode('utf-8')
        actual=hashlib.sha256(data).hexdigest()
        assert actual==expected[path], f'Patch verification failed for {path}: {actual}'
        p.write_bytes(data)
        print('Verified',path,flush=True)
subprocess.check_call([sys.executable,'build-31-icons.py'])
assert hashlib.sha256(Path('app/src/main/AndroidManifest.xml').read_bytes()).hexdigest()=='f08924c47089529b48ac5653672daf6ff7b1b588be809b37cd306f05131518ad'
print('Original package and signing key preserved',flush=True)


# Apply the small 1.0 update only after the previous APK source is reproduced.
ui=json.loads(Path('build-10-ui.json').read_text())
p=Path('app/src/main/assets/shift_widget_app.html')
s=p.read_bytes().decode('utf-8')
for a,b,v in reversed(ui['edits']):
    s=s[:a]+v+s[b:]
p.write_bytes(s.encode('utf-8'))
p=Path('app/src/main/assets/material-dashboard.css')
p.write_bytes(p.read_bytes()+ui['css'].encode('utf-8'))
p=Path('app/src/main/assets/material-dashboard.js')
s=p.read_text()
assert s.count('3.1 Beta 1 · локальное хранение')==1
p.write_text(s.replace('3.1 Beta 1 · локальное хранение','1.0 · локальное хранение'))
p=Path('app/build.gradle.kts')
s=p.read_text()
assert 'versionCode = 32' in s and 'versionName = "3.1-beta1"' in s
p.write_text(s.replace('versionCode = 32','versionCode = 33').replace('versionName = "3.1-beta1"','versionName = "1.0"'))
for p,sha in {
    'app/build.gradle.kts':'07104f96f2e1898f4b10c24b389edac37483d39ab7c9141d7dba2d0d8f95edfe',
    'app/src/main/assets/shift_widget_app.html':'31a0d8c9be5f4182ca47c73c334428741f4efcbd3524243640ccc7274895c617',
    'app/src/main/assets/material-dashboard.css':'de5b98a2479a06fa186c86888f6c448207132709b4aebf68dba2deaeff6b05ce',
    'app/src/main/assets/material-dashboard.js':'76899275af75ad5d2fd23566603c882c6169df9a6076dc88fc5163ba8383c17d',
}.items():
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==sha, '1.0 transfer differs: '+p
print('Version 1.0 source verified; package and signing key unchanged',flush=True)
