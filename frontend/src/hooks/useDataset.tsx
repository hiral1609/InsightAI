import React, { createContext, useCallback, useContext, useEffect, useState } from "react";
import { api, getErrorMessage } from "../services/api";
import type { Dataset } from "../types";
import { useAuth } from "../context/AuthContext";

interface DatasetContextType {
  datasets: Dataset[];
  activeDataset: Dataset | null;
  loading: boolean;
  setActiveDatasetId: (id: number) => void;
  refreshDatasets: () => Promise<Dataset[]>;
  loadDemoDataset: () => Promise<Dataset>;
}

const DatasetContext = createContext<DatasetContextType>({
  datasets: [],
  activeDataset: null,
  loading: false,
  setActiveDatasetId: () => {},
  refreshDatasets: async () => [],
  loadDemoDataset: async () => {
    throw new Error("Not initialized");
  },
});

export function DatasetProvider({ children }: { children: React.ReactNode }) {
  const { user } = useAuth();
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [activeId, setActiveId] = useState<number | null>(() => {
    const saved = localStorage.getItem("insightai_active_dataset_id");
    return saved ? Number(saved) : null;
  });
  const [loading, setLoading] = useState(false);

  const setActiveDatasetId = useCallback((id: number) => {
    setActiveId(id);
    localStorage.setItem("insightai_active_dataset_id", String(id));
  }, []);

  const refreshDatasets = useCallback(async () => {
    if (!user) {
      setDatasets([]);
      return [];
    }
    setLoading(true);
    try {
      const { data } = await api.get<Dataset[]>("/datasets");
      setDatasets(data);
      if (data.length > 0) {
        setActiveId((prev) => {
          const currentExists = prev !== null && data.some((d) => d.id === prev);
          const nextId = currentExists ? prev : data[0].id;
          localStorage.setItem("insightai_active_dataset_id", String(nextId));
          return nextId;
        });
      } else {
        setActiveId(null);
      }
      return data;
    } catch (err) {
      console.error(getErrorMessage(err));
      return [];
    } finally {
      setLoading(false);
    }
  }, [user]);

  useEffect(() => {
    if (user) {
      refreshDatasets();
    } else {
      setDatasets([]);
      setActiveId(null);
    }
  }, [user, refreshDatasets]);

  const loadDemoDataset = async (): Promise<Dataset> => {
    const { data } = await api.post<Dataset>("/datasets/demo");
    setDatasets((prev) => [data, ...prev.filter((d) => d.id !== data.id)]);
    setActiveDatasetId(data.id);
    return data;
  };

  const activeDataset = datasets.find((d) => d.id === activeId) || datasets[0] || null;

  return (
    <DatasetContext.Provider
      value={{ datasets, activeDataset, loading, setActiveDatasetId, refreshDatasets, loadDemoDataset }}
    >
      {children}
    </DatasetContext.Provider>
  );
}

export const useDatasets = () => useContext(DatasetContext);
