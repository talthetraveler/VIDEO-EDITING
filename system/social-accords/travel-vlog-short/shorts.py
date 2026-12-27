"""One entry per short. c = clip number, a/b = seconds, f = where the frame looks (0 left .. 1 right, or a list of (second, place)), z = zoom,
say = who says what (T = Tal, gold; X = the other person, white); tr = the same with exact times. title_y 250 = top, 1500 = under the captions."""
SH={}
SH["example"]=dict(file="01_Example",title=["First line of the title","second line"],title_y=1500,shots=[
 dict(c="0001",a=1.0,b=4.0,f=.5,say=[("T","The question?")]),
 dict(c="0001",a=4.0,b=8.0,f=[(4,.3),(8,.35)],z=1.2,say=[("X","The answer.")])])
