# demande du 29/12 : jamais deux messages à la fois. Une phrase (#dit) fait attendre la consigne du bas, qui revient ensuite ;
# elle se place sous les boutons « Libère ta lumière » et « Parler » au lieu de les recouvrir.
r("</style>","""body:has(#dit:not(.off):not(:empty)) #consigne{visibility:hidden}
body:has(:is(#libere,#parle):not([hidden])) #dit:is(.bas,:not(.bas)){top:calc(var(--haut,0px) + 172px)}
@media(max-height:460px){body:has(:is(#libere,#parle):not([hidden])) #dit:is(.bas,:not(.bas)){top:calc(var(--haut,0px) + 112px)}}
</style>""")
