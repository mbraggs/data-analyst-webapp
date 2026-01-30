// Session state management with Zustand

import { create } from 'zustand';

interface SessionState {
  sessionId: string | null;
  fileName: string | null;
  rowCount: number;
  columnCount: number;
  columns: string[];
  setSession: (data: {
    sessionId: string;
    fileName: string;
    rowCount: number;
    columnCount: number;
    columns: string[];
  }) => void;
  clearSession: () => void;
}

export const useSessionStore = create<SessionState>((set) => ({
  sessionId: null,
  fileName: null,
  rowCount: 0,
  columnCount: 0,
  columns: [],

  setSession: (data) => set({ ...data }),

  clearSession: () =>
    set({
      sessionId: null,
      fileName: null,
      rowCount: 0,
      columnCount: 0,
      columns: [],
    }),
}));
