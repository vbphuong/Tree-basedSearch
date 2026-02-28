export default function NodeLayer({ nodes, cellSize, onClick }: any) {
    return (
        <>
            {nodes.map((node: any) => (
                <g key={node.id}
                    onClick={(e) => {
                        e.stopPropagation();
                        onClick(node.id);
                    }}>
                    <circle
                        cx={node.x * cellSize + cellSize / 2}
                        cy={node.y * cellSize + cellSize / 2}
                        r={cellSize / 3}
                        fill="black"
                    />
                    <text
                        x={node.x * cellSize + cellSize / 2}
                        y={node.y * cellSize + cellSize / 2}
                        textAnchor="middle"
                        dy=".3em"
                        fontSize="10"
                        fill="white">
                        {node.id}
                    </text>
                </g>
            ))}
        </>
    )
}