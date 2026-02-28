import { useState } from "react";

export function useSearch() {
    const [method, setMethod] = useState("astar");
    const [resultPath, setResultPath] = useState<number[]>([]);
    const [resultCost, setResultCost] = useState<number | null>(null);
    const [expanded, setExpanded] = useState<number | null>(null);

    const handleSolve = async (
        nodes: any,
        edges: any,
        origin: number | null,
        destinations: number[]
    ) => {
        const nodeObj: any = {};
        nodes.forEach((n: any) => {
            nodeObj[n.id] = [n.x, n.y];
        });

        const edgeArr = edges.map((e: any) => ({
            from_node: e.from,
            to: e.to,
            cost: e.cost,
            oneWay: e.oneWay,
        }));

        const response = await fetch(
            "https://pathsearch-production.up.railway.app/solve",
            {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    nodes: nodeObj,
                    edges: edgeArr,
                    origin,
                    destinations,
                    method,
                }),
            }
        );

        const data = await response.json();

        let fullPath = data.path || [];

        if (origin !== null && fullPath[0] !== origin) {
            fullPath = [origin, ...fullPath];
        }

        setResultPath(fullPath);
        setResultCost(data.cost ?? null);
        setExpanded(data.expanded ?? null);
    };

    return {
        method,
        setMethod,
        resultPath,
        resultCost,
        expanded,
        handleSolve,
    };
}