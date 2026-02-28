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