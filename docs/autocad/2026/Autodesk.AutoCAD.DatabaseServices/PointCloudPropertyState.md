### Description

Defines the current state of supported properties in the point cloud data.

### C#

```
public enum PointCloudPropertyState {
  All = 1,
  None = -1,
  Some = 0
}
```

### Visual Basic

```
Public Enum PointCloudPropertyState
  All = 1
  None = -1
  Some = 0
End Enum
```

### Members

| Members | Description |
| --- | --- |
| All = 1 | All scans in the point cloud have the property. |
| None = -1 | No scan in the point cloud has the property. |
| Some = 0 | Some scans in the point cloud have the property and some do not have the property. |
