### Description

This .NET class wraps the `DataLinkOption` ObjectARX class.

It provides options for data links.

### C#

```
public enum DataLinkOption {
  None,
  Anonymous,
  PersistCache
}
```

### Visual Basic

```
Public Enum DataLinkOption
  None
  Anonymous
  PersistCache
End Enum
```

### Members

| Members | Description |
| --- | --- |
| None | There are no options for the data link. |
| Anonymous | Data link is anonymous and shouldn't be displayed in data link manager. |
| PersistCache | Data link has a persist cache. |
