"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function DashboardPage() {
  const [notifications, setNotifications] = useState([]);

  // Fetch existing notifications
  const fetchNotifications = async () => {
    const res = await api.get("/notifications/");
    setNotifications(res.data);
  };

  // Mark notification as read
  const markRead = async (id: any) => {
    await api.patch(`/notifications/${id}/mark-read/`);
    fetchNotifications();
  };

  useEffect(() => {
    fetchNotifications();

    // Connect to WebSocket
    const socket = new WebSocket("ws://localhost:8000/ws/notifications/");

    socket.onmessage = (e) => {
      const data = JSON.parse(e.data);
      alert(`🔔 ${data.title}\n${data.message}`);
      fetchNotifications();
    };

    socket.onclose = () => console.log("WebSocket closed");

    return () => socket.close();
  }, []);

  return (
    <div style={{ maxWidth: 500, margin: "50px auto" }}>
      <h2>Admin Dashboard</h2>
      <h3>Notifications</h3>
      {notifications.length === 0 && <p>No notifications yet.</p>}
      {notifications.map((n: any) => (
        <div
          key={n.id}
          style={{
            background: n.is_read ? "black" : "#333333",
            border: "1px solid #ccc",
            marginBottom: 10,
            padding: 10,
          }}
        >
          <strong>{n.title}</strong>
          <p>{n.message}</p>
          {!n.is_read && (
            <button onClick={() => markRead(n.id)}>Mark as Read</button>
          )}
        </div>
      ))}
    </div>
  );
}
