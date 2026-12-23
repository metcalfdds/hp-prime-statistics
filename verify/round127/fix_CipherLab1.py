"""fix_CipherLab1.py: builds version 1.05 of CipherLab1_Claude from version 1.04 (round 127); the file keeps its name"""
from pk import Text
p = Text('cipherlab/CipherLab1_Claude.txt'); r = p.r
r('''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''', '''// Version 1.05, 22 Dec 2026, Roger D. Metcalf and Claude, round 127:
//   Homophonic Code, codes of my own: the divide key makes a fraction in the form, so
//     "15 03 / 24" came in as "15 (03/24)" and lost two letters; a dot or a / now ends a word
//     wherever it stands, and ( and ) count as spaces;
//   Weigh the Evidence: the word "decibans" stays whole when letters are taken back;
//   Enigma: the touch keys Message and Machine, too wide for their keys, are Text and Lamps;
//   Slide says "moved back 1 place".
// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''')
r('version 1.04, December 2026.', 'version 1.05, December 2026.')
r('''    IF ch==32 THEN
      IF nT>0 THEN
        IF nT==1 AND (tokL(1)==47 OR tokL(1)==46) THEN
          outL(SIZE(outL)+1):=-1;
        ELSE
          okV:=1; vV:=0;
          IF nT>2 THEN okV:=0; END;
          FOR nn FROM 1 TO nT DO
            IF tokL(nn)<48 OR tokL(nn)>57 THEN okV:=0; ELSE vV:=vV*10+tokL(nn)-48; END;
          END;
          IF okV==1 THEN outL(SIZE(outL)+1):=vV; ELSE outL(SIZE(outL)+1):=-2; END;
        END;
        nT:=0;
      END;
    ELSE
''', '''    // a space, a dot, a / and the ( and ) that the form puts around a
    // fraction all end a group; the dot and the / end a word too
    IF ch==32 OR ch==40 OR ch==41 OR ch==46 OR ch==47 THEN
      IF nT>0 THEN
        okV:=1; vV:=0;
        IF nT>2 THEN okV:=0; END;
        FOR nn FROM 1 TO nT DO
          IF tokL(nn)<48 OR tokL(nn)>57 THEN okV:=0; ELSE vV:=vV*10+tokL(nn)-48; END;
        END;
        IF okV==1 THEN outL(SIZE(outL)+1):=vV; ELSE outL(SIZE(outL)+1):=-2; END;
        nT:=0;
      END;
      IF ch==46 OR ch==47 THEN outL(SIZE(outL)+1):=-1; END;
    ELSE
''')
r('''      IF nRead<4 THEN TEXTOUT_P("decibans",G2,34,26,1,RGB(130,130,130)); END;
''', '''      // the word in the corner reaches to about 80
      IF xa<84 THEN TEXTOUT_P("decibans",G2,34,26,1,RGB(130,130,130)); END;
''')
r('C1Bar({"Message","Set",IFTE(viewNo==1,"Wiring","Machine"),"Unlock","Help","Menu"});', 'C1Bar({"Text","Set",IFTE(viewNo==1,"Wiring","Lamps"),"Unlock","Help","Menu"});')
r('"this message, moved back "+C1Fmt(tryS)+" places"', '"this message, moved back "+C1Fmt(tryS)+IFTE(tryS==1," place"," places")')
p.save()
