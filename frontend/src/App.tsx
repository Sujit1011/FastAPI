import { useEffect, useState } from 'react'
import axios from 'axios'
import './App.css'

interface Item {
  id: number
  title: string
  description: string | null
  completed: boolean
  created_at: string
  updated_at: string
}

function App() {
  const [items, setItems] = useState<Item[]>([])
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  // Fetch all items
  const fetchItems = async () => {
    try {
      setLoading(true)
      const response = await axios.get('/api/items')
      setItems(response.data)
      setError('')
    } catch (err) {
      setError('Failed to fetch items')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  // Create new item
  const handleAddItem = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!title.trim()) {
      setError('Title is required')
      return
    }

    try {
      const response = await axios.post('/api/items', {
        title,
        description: description || null,
        completed: false
      })
      setItems([...items, response.data])
      setTitle('')
      setDescription('')
      setError('')
    } catch (err) {
      setError('Failed to create item')
      console.error(err)
    }
  }

  // Toggle item completion
  const toggleComplete = async (item: Item) => {
    try {
      const response = await axios.put(`/api/items/${item.id}`, {
        completed: !item.completed
      })
      setItems(items.map(i => i.id === item.id ? response.data : i))
    } catch (err) {
      setError('Failed to update item')
      console.error(err)
    }
  }

  // Delete item
  const deleteItem = async (id: number) => {
    try {
      await axios.delete(`/api/items/${id}`)
      setItems(items.filter(i => i.id !== id))
    } catch (err) {
      setError('Failed to delete item')
      console.error(err)
    }
  }

  useEffect(() => {
    fetchItems()
  }, [])

  return (
    <div className="container">
      <h1>FastAPI + React App</h1>
      
      <form onSubmit={handleAddItem} className="form">
        <input
          type="text"
          placeholder="Enter item title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
        <textarea
          placeholder="Enter description (optional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          rows={3}
        />
        <button type="submit">Add Item</button>
      </form>

      {error && <div className="error">{error}</div>}

      {loading ? (
        <p>Loading items...</p>
      ) : (
        <div className="items-list">
          {items.length === 0 ? (
            <p>No items yet. Create one to get started!</p>
          ) : (
            <ul>
              {items.map((item) => (
                <li key={item.id} className={item.completed ? 'completed' : ''}>
                  <div className="item-content">
                    <input
                      type="checkbox"
                      checked={item.completed}
                      onChange={() => toggleComplete(item)}
                    />
                    <div className="item-text">
                      <h3>{item.title}</h3>
                      {item.description && <p>{item.description}</p>}
                      <small>Created: {new Date(item.created_at).toLocaleDateString()}</small>
                    </div>
                  </div>
                  <button
                    onClick={() => deleteItem(item.id)}
                    className="delete-btn"
                  >
                    Delete
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </div>
  )
}

export default App
