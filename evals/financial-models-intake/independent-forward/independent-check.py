import json
from decimal import Decimal as D, localcontext
from pathlib import Path
p=Path(__file__).resolve().parent
i=json.loads((p/'valuation-input.json').read_text())
o=json.loads((p/'dcf-results.json').read_text())
checks=[]
with localcontext() as ctx:
 ctx.prec=60
 tol=D('1e-40')
 bridge=i['bridge']
 adjustment=sum(D(bridge[k]) for k in ['cash','non_operating_assets'])-sum(D(bridge[k]) for k in ['debt','preferred','non_controlling_interest'])
 flows=[D(r['ebit'])-D(r['operating_cash_tax'])+D(r['da'])-D(r['capex'])-D(r['delta_nwc']) for r in i['forecast']]
 for row,w in enumerate(i['sensitivity']['wacc']):
  for col,g in enumerate(i['sensitivity']['terminal_growth']):
   w,g=D(w),D(g); cell=o['sensitivity']['cells'][row][col]
   if w<=g:
    assert cell['status']=='invalid_rate_pair' and all(cell[k] is None for k in ['enterprise_value','equity_value','per_share'])
   else:
    pv=sum(f/(1+w)**t for t,f in enumerate(flows,1))
    ev=pv+flows[-1]*(1+g)/(w-g)/(1+w)**len(flows)
    eq=ev+adjustment
    assert abs(D(cell['enterprise_value'])-ev)<tol
    assert abs(D(cell['equity_value'])-eq)<tol
    assert abs(D(cell['per_share'])-eq/D(bridge['diluted_shares']))<tol
   checks.append({'wacc':str(w),'growth':str(g),'matched':True,'status':cell['status']})
 basecell=o['sensitivity']['cells'][i['sensitivity']['wacc'].index(i['wacc'])][i['sensitivity']['terminal_growth'].index(i['terminal_growth'])]
 assert all(basecell[k]==o['base'][k] for k in ['enterprise_value','equity_value','per_share'])
 assert abs(D(o['base']['enterprise_value'])-flows[0]/D(i['wacc']))<tol # flat flow, zero-growth perpetuity sanity check
 result={'checks':checks,'base_grid_match':True,'flat_fcff_perpetuity_match':True,'comparison_absolute_tolerance':str(tol),'scope':'Independent Decimal annual end-year arithmetic only; no workbook or source verification'}
(p/'independent-check.json').write_text(json.dumps(result,indent=2)+'\n')
