"""fix_TTestLabG.py -- round 105: TTestLabG beta ver03 from beta ver02, with the replacements of fix_TTestLab.py and its own few."""
from fix_TTestLab import B, common, note
b = B('programs/TTestLabG_beta_ver02.txt', 'programs/TTestLabG_beta_ver03.txt')
common(b, 'tz')
b.r('// TTESTLABG - beta ver02   (the', '// TTESTLABG - beta ver03   (the')
b.r('  tzX2 := {17.375,20.375,20,20,18.375,18.625,18.625,15.25,16.5,18,16.25,18,12.75,15.5,18};\n', '  tzX2 := {17.375,20.375,20,20,18.375,18.625,18.625,15.25,16.5,18,16.25,18,12.75,15.5,18};\n  tzK1 := 3; tzK2 := 3;\n')
b.r('  tzX2 := {1.00,0.76,0.99,1.10,1.85};\n', '  tzX2 := {1.00,0.76,0.99,1.10,1.85};\n  tzK1 := 2; tzK2 := 2;\n')
b.r('": larger, so a safer test."', '": never smaller, so a safe test."')
note(b, 'tz', "Step 2 called the t crit of the hand rule \"larger\" also when it is the same number; it says \"never smaller, so a safe test\" now.", "")
b.write()
