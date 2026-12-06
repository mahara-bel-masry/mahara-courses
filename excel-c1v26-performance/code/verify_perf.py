# R: independent Python checks of the LO run in run/perf26.json (Python 3.10.12).
import json
d={k:v[0] for k,v in json.load(open('/downloads/dabi/x26/run/perf26.json',encoding='utf-8')).items()}
f=float
out={}
n_iters=int(d['nonvol_iters']); n_tot=f(d['nonvol_total_s']); v_iters=int(d['vol_iters']); v_tot=f(d['vol_total_s'])
out['nonvol_ms_per_recalc']=n_tot/n_iters*1000
out['vol_ms_per_recalc']=v_tot/v_iters*1000
out['vol_over_nonvol_ratio']=out['vol_ms_per_recalc']/out['nonvol_ms_per_recalc']
out['sum_check_expected']=sum(range(1,20001))
out['sum_check_lo']=int(float(d['sumA_initial']))
out['sum_check_match']=out['sum_check_expected']==out['sum_check_lo']
out['sum_after_edit_expected']=sum(range(2,20001))+999999
out['sum_after_edit_lo']=int(float(d['manual_after_calc']))
out['sum_after_edit_match']=out['sum_after_edit_expected']==out['sum_after_edit_lo']
out['manual_stale_value_equals_initial']=d['manual_before_calc']==d['sumA_initial']
out['nonvol_stable']=d['nonvol_before']==d['nonvol_after']
out['rand_changed']=d['rand_before']!=d['rand_after']
out['conv100_value']=f(d['conv100_value'])
out['conv100_gap_to_20']=abs(20-f(d['conv100_value']))
out['conv100_within_epsilon']=out['conv100_gap_to_20']<0.001
out['conv5_error']=int(d['conv5_err'])
out['circ_noiter_error']=int(d['circ_noiter_err'])
out['circ_iter_error']=int(d['circ_iter_err'])
out['iter_enabled_readback']=d['iter_enabled']
out['fill_40000_cells_s']=f(d['fill_40000_cells_s'])
json.dump(out,open('/downloads/dabi/x26/run/verify26.json','w'),indent=1,ensure_ascii=False)
print(json.dumps(out,indent=1,ensure_ascii=False))
