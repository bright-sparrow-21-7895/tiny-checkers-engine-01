# Tiny checkers engine (MIT, see LICENSE and README). The engine source
# is packed below with zlib + base85 so the whole entry fits the
# 4,096-byte cap; at start-up it unpacks and execs itself. Unpacked, it
# is a bitboard alpha-beta checkers engine: iterative deepening, a
# transposition table, PVS, capture extension (quiescence) and an
# incremental evaluation (material, king value, advancement, centre,
# back-rank guard, king centrality, trade bonus), searching to a fixed
# node budget per move: deterministic, no clock, no randomness.
import zlib, base64
exec(zlib.decompress(base64.b85decode(b"""c-p;L|8LsJ691jQVxLcH*DX*WU)n;bRPI{cl_siMn*4yc%Gm4R#@NPdNTW3GZ-
1YewT(?k?%vbsAq944XJ=;T`)+;_lOVbg?n1d&D%C<omqDb2JpE&0x5X&P=CPA{!U>aw)0(Ty>5Cv!sgng8B|N1P6$Q~{v+;|_QY
X?$tb;6wBau1tP&LJ;^Dj-
|I!U%pl~6x26=|$CMG(2ETB;~>LZLSJl1m3<11BU>S0JgI!tpjv<T4tF;5!Ayx#M27!0Jj|t|3{Ik<F?T2H8!M1o0H8%;RXSaftW
959Ns{_LP{fy-SseM5SUGZ&V*A0M}&@1v(4dCXj?1#_rV%F!17Kq_l1~f@Kn?nfR_r@ECIG8+@(PFbwAHRIS!ZXXRX_X`D8`iXkx
DD%u2T98Im$x8ry3zn*=2cXs~m>*tTwtnmdH(^hvTo{4Vn)j)ix%^QB4iWRgZAjqYX2R*yr5cs4`;RACe-
n<dLrjT+ao`?fmoScZREq*e9mTZ8#Hg6$PP?Pkq*Yj;6s-pFhY^bD^-
KJ=DZLDL!zpWC|VvwD)rjG;tgMBKV3y(#?uV1bPzUYXPp>V{BcqO1gGo90POM^aNrYjuukhaeRZ7>r#C*gCsix14A7{~CO*Lha?x
^=#a`HBy9UT(ol<-9!Qi;vRNg@zS;H4<`~t&>p6nxw2sQlO`aX>IMzP;_i@-)^&JP1c-jjc&6hqrJ=K!{1_KH@-
}8yxTkY(kC7OFzpcWPxt}kqm&&s=s;klYgW4X3Y_U6U+I~ZUS&^HnDxe6zzEV|$YE2w#45STF<{t!O00?9GjY%xh;eoLPdfDy_;0
7_j0|}|O6rltQ~Ek$58%0P<|@>RwAO-?6RuA(&?#Qp#abixqf`u`;6CU-AHtVPWQcW~BOe+l@DB6cy!rIgbVV9l(y7hx0LPX{F46
}pa7XYx7c@`JJhe%t<Hq?ZY1KGJx6=U<h-u?)x~4Bg<qq0G7bN!M+Kuz^mT>RY5q6CKig1bcDB)i}vmg9;-
!UIJz!9wf$Ju+pyB+cDnRq=Alfog-eq%R)i_AFOE>$E)O>xl_V`Nh=cZ0PC)`+yLJvM_;@5Ml53#?q+TNw>R?7CRO&YwUU2p9Gfz
kZ%-Z-
%vXMr<)kT+LX_=6Vr?ia^_x6k?Tdo`@EH212g@2;1`@`xc@gW(!G%>Ka0SVrd|*E=dDp@=Lv9$1JJo?27nGy=t<2PsG1NsCPjTGA
pr+7{IM(Mi-mh7=I`!Oa~b4Bu*sM>)c@e-oeppTgXDo04YA?q#;f0LRpZJ^#lMEVo%-
Gtj;WVdg;b=j?m+C2#|~74A6|Apv>St#EP;YTB~~`SguLBR<IOC5c?-Z8p4-
0@8d}HAsq#(gw3|h`((AYlc25eBs55ra4e8IqD;{3^pJBh`#w=RXrGl;Yz{rrBx!#u3+Z(ivP&%&4~HW0V4poAxho?Q*~l)F2k`n
u{lJ*P|6kW5SIA=a0#4*rF93kOK<|1%eqc$y3YuB`pd~=Mu!JO2>^Egjph&Ic_I9<jl4>XmI7u}Lz%=xipxSTpgy2&&yB-w-C;-
fHY)rx8$j*TkUHB=pg$fBq*{g^At36}|B9kylwV}ig3}j|`J|>M!v$)U`w8!lDY%KoyX@SD!Bj4etHO=NofaV7^c6RGlrbN(kAzt
qR3%j{}A!DnMkr|3VMRzvU#+<p~dlels{}QQmNA2}VyCc%j1(uD|`&4y`_=Kql0TEH?hr@`>Lc2zf?7FDz8jB~xa>9z~i?K1xLj-
beKrS^-
dw!DT7^CVjrJJY?dro|%ZsZcdhre;|EXI4N0N2_$Q2*DE5nEI=QJR3o%6H>+lu0Vd2L>*&{R!w*S8X~D;H>ACJOW}><if{I7wOFF
4!v5F#7%@QI&U~OE;nM1D@+pRGN1iMy%8L;TWHQe(Bxszogtez0T@hzr9#xa<GV$Uxmpw2VW-SErVUwcpn~1{+Ngy2a#QYTb-
8#$14&q*cnS4P9ggSa2EuTMNIlWEzJUY95q&{x&_WAGw8e`T;`Q;MAg=F~>z1xEp)SiKdl|W5QLg?!$yeb3=rd?Mrt$G1k2TkU*T
+1;@oDlBWf50Dsy~x9u67c10LrL8Y?WFij6n18&*DgJkD_2DA6C)5rr86`>U9S9MkpC#a(eSaa~h-
xGwd=P0S%<N+QNGUoGwE!cBzvd6L&gvpFyP0HA&t=+k~+Zc_4fSnsU0_v^DOYbgE(KEa#phmi-;~-
`?`_5J2{ak;`L5@Pr7i5WyEB@{ULH?m$FTe>zpKho+xXdWsU4YZa_rkD#i;AbejClNN%Z%Go3+j8`N@lc-TpQ07BuQdG1kJd%)@*
@YJB%?>B0TIu@lIXPiDD7o!cL*Sf%^a*VGPaLMIpN)7!R`2Jg-
{f|8y<H?H?2{ZoY1AcSSHu2PIaj<inM~mibl;GaWO{^0)XDeq$m<p`<EJKRH3@>RrCr7>0G!AY2UTg0kNn-bT+KIbQo6tNaq%f~|
96W0vQ@2>@M_n}xFnP3YgshMAud$OqVg`0^9ucvSF&IqUQswgLZ(Qu-*}*F{+`@#kBi2r-
X3!*2>n`be6JlP4UxqAn^5fDfk52n)af?uz5Q}po-
3_ZH{w7#m6SIx>@86!(!?|^qln?GrSeIc?jnx0dZ=3EihZ<{pmmYUjm=rG6pjl<6=O27;mZeHX8M$(-B3Aco-
$0WL$(>1YKP(Ru_>^~GADeIWV`ixolcP~nZ>|Vj&7ydGIi^qQl_%>rfwGwCzEX5H5mvL|0=}-h2K!dJ9c?E-
Tp6W_ul5mlFpvwY_iav)Lh9*ICq|wx_e!$o^%Qo$vp74IrxXGlC0K|RFe^XjG?ff%~W<byE!J-
nZ)tu#Ul_Ep8BI|`?L9#U#UgGS)9xn(lcz^TQ3tW=XP5~ZtN*K=t4Q3O7-
y8qI)Xpcq_X}l+_m&?l58CI`l04f_7VX<~TJ6xel_$E_+O4Tz_PWTb83ms!K;_A;Q@4WUBL4*65}B3f%sEGWo<BqTO^mz0qy;Bgm
w0-6nT^LF?jHwdn|VmWj-
0DOZI?$~UnxL0it;1=i)ln%;jUOZj<>p2T#P%GA^z6CKn|7@~AHV%1wOE}f;an&S4Z4C>3Nr86g6Ym0k6%R|Dns^&G+cF}I)b^49
o)2*#O=|K;8#s34WSzE&j89if+_%Ub5Hw3jQJHR5W0yx~F{z~m52JL&f*<e}o5kwr7H-})5U-
EEuLiZZXa#Rv@WR({tUV4Dy^#v$i>`-
hm#qJKpi!H_OBNRtOaeKQ7w!O4hv|E1OXj}7~<n~ryUTyZJ?ErD^ql(%ldyjVRHW#(qOi8lh25dOEfyMsNC#&%YS<f;?6_(Zh9tV
+R=iEL%KiDSNxl1J}OULxY?d9|-
4W7>6`ZPiQaATf}`3*zhX9z3+Ade4E8&bsR3~`;>je;0CB@y6u|LJuQ>8JLcxTb&36hJR^t{F;$3OtOpR=j{wwvWkw00H(G_y""")))
