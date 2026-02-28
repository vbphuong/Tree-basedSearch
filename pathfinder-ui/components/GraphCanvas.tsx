"use client";

import { NodeType, EdgeType } from "@/hooks/useGraph";

type Props = {
    step: number;
    gridSize: number;
    cellSize: number;
    canvasSize: number;
    nodes: NodeType[];
    edges: EdgeType[];
    origin: number | null;
    destinations: number[];
    resultPath: number[];
    handleGridClick: (e: React.MouseEvent<SVGSVGElement>) => void;
    handleNodeClick: (id: number) => void;
    isEdgeInPath: (from: number, to: number, path: number[]) => boolean;
};

export default function GraphCanvas({
    step,
    gridSize,
    cellSize,
    canvasSize,
    nodes,
    edges,
    origin,
    destinations,
    resultPath,
    handleGridClick,
    handleNodeClick,
    isEdgeInPath,
}: Props) {
    return (
        <svg
            width={canvasSize}
            height={canvasSize}
            className="border bg-white"
            onClick={(e) => {
                if (step === 1) handleGridClick(e);
            }}
        >
            <defs>
                <marker
                    id="arrow"
                    markerWidth="10"
                    markerHeight="10"
                    refX="10"
                    refY="5"
                    orient="auto"
                >
                    <path d="M0,0 L10,5 L0,10 Z" fill="black" />
                </marker>
            </defs>

            {/* GRID */}
            {Array.from({ length: gridSize + 1 }).map((_, i) => (
                <line
                    key={"v" + i}
                    x1={i * cellSize}
                    y1={0}
                    x2={i * cellSize}
                    y2={canvasSize}
                    stroke="#eee"
                />
            ))}

            {Array.from({ length: gridSize + 1 }).map((_, i) => (
                <line
                    key={"h" + i}
                    x1={0}
                    y1={i * cellSize}
                    x2={canvasSize}
                    y2={i * cellSize}
                    stroke="#eee"
                />
            ))}

            {/* EDGES */}
            {edges.map((edge, index) => {
                const fromNode = nodes.find((n) => n.id === edge.from);
                const toNode = nodes.find((n) => n.id === edge.to);
                if (!fromNode || !toNode) return null;

                const isInPath = isEdgeInPath(edge.from, edge.to, resultPath);

                const x1 = fromNode.x * cellSize + cellSize / 2;
                const y1 = fromNode.y * cellSize + cellSize / 2;
                const x2 = toNode.x * cellSize + cellSize / 2;
                const y2 = toNode.y * cellSize + cellSize / 2;

                return (
                    <line
                        key={index}
                        x1={x1}
                        y1={y1}
                        x2={x2}
                        y2={y2}
                        stroke={isInPath ? "red" : "black"}
                        strokeWidth={isInPath ? 4 : 2}
                        markerEnd={edge.oneWay ? "url(#arrow)" : undefined}
                    />
                );
            })}

            {/* NODES */}
            {nodes.map((node) => (
                <g
                    key={node.id}
                    onClick={(e) => {
                        e.stopPropagation();
                        handleNodeClick(node.id);
                    }}
                    className="cursor-pointer"
                >
                    <circle
                        cx={node.x * cellSize + cellSize / 2}
                        cy={node.y * cellSize + cellSize / 2}
                        r={cellSize / 3}
                        fill={
                            node.id === origin
                                ? "green"
                                : destinations.includes(node.id)
                                    ? "red"
                                    : "black"
                        }
                    />
                    <text
                        x={node.x * cellSize + cellSize / 2}
                        y={node.y * cellSize + cellSize / 2}
                        textAnchor="middle"
                        dy=".3em"
                        fontSize="10"
                        fill="white"
                    >
                        {node.id}
                    </text>
                </g>
            ))}
        </svg>
    );
}