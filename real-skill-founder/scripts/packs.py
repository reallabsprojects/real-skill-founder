"""Build bounded project capability shortlists from curated queries."""
def build(r, task, project=None, agent='generic', online=False, max_gaps=3):
    r.need(0<len(task.strip())<=20000,'Task length out of range'); r.need(1<=max_gaps<=5,'max-gaps must be 1–5')
    baseline=r.plan(task,r.inventory(project,agent) if project else [])
    gaps=[x for x in baseline['capabilities'] if x['status']=='candidate-gap']; results=[]; rate_limited=False
    for gap in gaps[:max_gaps]:
        entry={'capability':gap['capability'],'query':gap['search_query'],'status':'not searched'}
        if rate_limited:
            entry.update(status='deferred',reason='GitHub is rate limited; no request was sent for this item.')
        elif online:
            try:
                result=r.inspect_candidates(gap['search_query'],2); entry.update(status='unreviewed',candidates=result['candidates'][:3],incomplete=result['incomplete'],skipped=result['skipped'])
            except r.RateLimited as e:
                rate_limited=True
                entry.update(status='rate limited',reason=str(e))
            except r.Failure as e: entry.update(status='search failed',reason=str(e))
        results.append(entry)
    return {'plan':baseline,'shortlist':results,'remaining_gaps':len(gaps)-len(results),'network_enabled':online,'installation':'none; review each selected package and approve separately'}
