import itertools
P=list(itertools.permutations(range(5)))
res=set()
for border in ['ends','left','right']:
 for imm in [True,False]:
  sols=[]
  for nat in P:
    gr,en,fr,br,sp=nat
    for tm in P:  # departure times 5,6,7,8,9 -> positions
      t5,t6,t7,t8,t9=tm
      if gr!=t6 or en!=t9 or sp!=t7: continue
      for col in P:
        black,blue,green,red,white=col
        if black!=2 or fr!=blue or black!=t8: continue
        if abs(t7-white)!=1: continue
        for car in P:
          coffee,cocoa,rice,corn,tea=car
          if gr!=coffee: continue
          if imm:
            if blue+1!=coffee: continue
          else:
            if not blue<coffee: continue
          if abs(rice-green)!=1: continue
          if abs(corn-rice)!=1: continue
          if border=='ends' and corn not in (0,4): continue
          if border=='left' and corn!=0: continue
          if border=='right' and corn!=4: continue
          for dst in P:
            mars,man,gen,ham,ps=dst
            if imm:
              if cocoa+1!=mars or mars+1!=sp: continue
            else:
              if not(cocoa<mars and mars<sp): continue
            if br!=man or gen!=t5 or red!=ham or ham!=t6: continue
            names=['Ελληνικό','Αγγλικό','Γαλλικό','Βραζιλιάνικο','Ισπανικό']
            sols.append((names[nat.index(ps)],names[nat.index(tea)],nat,car,dst))
  print(border,imm,len(sols),set((s[0],s[1]) for s in sols))
