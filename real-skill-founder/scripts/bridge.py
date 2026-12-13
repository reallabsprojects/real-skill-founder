"""Optional local MCP v1 read-only bridge. No installation tools exposed."""
from pathlib import Path
import argparse
import sys
sys.dont_write_bytecode = True
import rsf

def operations(project, agent, enable_network=False):
    def analyze_project(task: str) -> dict:
        """Analyze project capability gaps locally; no network."""
        rsf.need(0<len(task.strip())<=20000,'Task length out of range')
        return rsf.plan(task,rsf.inventory(project,agent))
    def list_project_skills() -> dict:
        """List skills in the configured project only."""
        return {'skills':rsf.inventory(project,agent)}
    def recommend_capability(capability: str) -> dict:
        """Search public GitHub for a curated capability, only when network enabled."""
        allowed={q for _,queries in __import__('discovery').PROFILES.values() for q in queries}
        rsf.need(enable_network and capability in allowed,'Network disabled or capability is not a curated generic query')
        return rsf.inspect_candidates(capability,2)
    return analyze_project,list_project_skills,recommend_capability

def main():
    p=argparse.ArgumentParser(); p.add_argument('--project',required=True,type=Path); p.add_argument('--agent',required=True,choices=rsf.TARGETS); p.add_argument('--enable-network',action='store_true'); a=p.parse_args()
    root=a.project.resolve(strict=True); rsf.need(root.is_dir(),'Project directory required')
    from mcp.server.fastmcp import FastMCP
    server=FastMCP('RealSkillFounder')
    for fn in operations(root,a.agent,a.enable_network): server.tool()(fn)
    server.run(transport='stdio')
if __name__=='__main__': main()
