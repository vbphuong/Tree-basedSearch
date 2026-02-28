import { useState } from "react";

export type NodeType = {
    id: number;
    x: number;
    y: number;
};

export type EdgeType = {
    from: number;
    to: number;
    cost: number;
    oneWay: boolean;
};

export function useGraph(step: number) {
    const gridSize = 20;
    const cellSize = 30;
    const canvasSize = gridSize * cellSize;

    const [nodes, setNodes] = useState<NodeType[]>([]);
    const [edges, setEdges] = useState<EdgeType[]>([]);
    const [nextId, setNextId] = useState(1);

    const [selectedNode, setSelectedNode] = useState<number | null>(null);

    const [showEdgeForm, setShowEdgeForm] = useState(false);
    const [tempFrom, setTempFrom] = useState<number | null>(null);
    const [tempTo, setTempTo] = useState<number | null>(null);
    const [tempCost, setTempCost] = useState(1);
    const [tempOneWay, setTempOneWay] = useState(false);

    const [origin, setOrigin] = useState<number | null>(null);
    const [destinations, setDestinations] = useState<number[]>([]);

    const handleGridClick = (e: React.MouseEvent<SVGSVGElement>) => {
        if (step !== 1) return;

        const rect = e.currentTarget.getBoundingClientRect();
        const gx = Math.floor((e.clientX - rect.left) / cellSize);
        const gy = Math.floor((e.clientY - rect.top) / cellSize);

        if (nodes.find((n) => n.x === gx && n.y === gy)) return;

        setNodes([...nodes, { id: nextId, x: gx, y: gy }]);
        setNextId(nextId + 1);
    };

    const isEdgeInPath = (from: number, to: number, resultPath: number[]) => {
        for (let i = 0; i < resultPath.length - 1; i++) {
            if (
                (resultPath[i] === from && resultPath[i + 1] === to) ||
                (resultPath[i] === to && resultPath[i + 1] === from)
            ) {
                return true;
            }
        }
        return false;
    };

    const handleNodeClick = (id: number) => {
        if (step === 1) {
            if (selectedNode === null) {
                setSelectedNode(id);
            } else if (selectedNode !== id) {
                setTempFrom(selectedNode);
                setTempTo(id);
                setShowEdgeForm(true);
                setSelectedNode(null);
            }
        }

        if (step === 2) {
            if (origin === null) {
                setOrigin(id);
                return;
            }

            if (id === origin) {
                setOrigin(null);
                return;
            }

            if (destinations.includes(id)) {
                setDestinations(destinations.filter((d) => d !== id));
            } else {
                setDestinations([...destinations, id]);
            }
        }
    };

    const createEdge = () => {
        if (tempFrom === null || tempTo === null) return;

        setEdges([
            ...edges,
            {
                from: tempFrom,
                to: tempTo,
                cost: tempCost,
                oneWay: tempOneWay,
            },
        ]);

        setShowEdgeForm(false);
        setTempCost(1);
        setTempOneWay(false);
    };

    return {
        gridSize,
        cellSize,
        canvasSize,
        nodes,
        edges,
        origin,
        destinations,
        showEdgeForm,
        tempFrom,
        tempTo,
        tempCost,
        tempOneWay,
        setTempCost,
        setTempOneWay,
        setShowEdgeForm,
        handleGridClick,
        handleNodeClick,
        createEdge,
        isEdgeInPath,
        setOrigin,
        setDestinations,
    };
}