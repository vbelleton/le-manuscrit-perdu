# Ticket 226 : dans la grotte, les passerelles presque jointives deviennent un escalier continu.
r("""const PLATES=[ // passerelles traversables par-dessous
 [540,880,140],[1010,880,130],[1190,805,130],[1340,710,120],
 [1610,880,110],[1760,800,120],[3830,640,130],
 [3478,928,82]];""","""const PLATES=[ // passerelles traversables par-dessous
 [540,880,140],[1010,880,180],[1190,805,150],[1340,710,120],
 [1610,880,150],[1760,800,120],[3830,640,130],
 [3478,928,82]];""")
