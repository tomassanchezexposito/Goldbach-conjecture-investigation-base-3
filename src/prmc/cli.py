"""PRMC research CLI. Verify the entire archive before reporting queries."""
import argparse
from pathlib import Path
from prmc import Archive, encode, encode_best

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    e=sub.add_parser('encode');e.add_argument('input');e.add_argument('output');e.add_argument('--wheel',type=int,default=30030);e.add_argument('--block',type=int,default=65536);e.add_argument('--sum',type=int);e.add_argument('--auto-wheel',action='store_true')
    for name in ('decode','verify','contains','rank','select'):
        a=sub.add_parser(name);a.add_argument('input')
        if name=='decode':a.add_argument('output')
        if name in ('contains','rank','select'):a.add_argument('value',type=int)
    args=p.parse_args()
    if args.command=='encode':
        with open(args.input,encoding='utf-8') as f:
            vals=(int(s.strip()) for s in f if s.strip())
            b=encode_best(vals,B=args.block,N=args.sum) if args.auto_wheel else encode(vals,args.wheel,args.block,args.sum)
        Path(args.output).write_bytes(b);print(len(b),'bytes');return
    a=Archive(Path(args.input).read_bytes());a.verify()
    if args.command=='verify':print('PASS',a.count,'values')
    elif args.command=='decode':
        with open(args.output,'w',encoding='utf-8') as f:
            for x in a.values():f.write(str(x)+'\n')
    else:print(getattr(a,args.command)(args.value))
if __name__=='__main__':main()
