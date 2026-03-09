### Description

These values specify the data types that can be represented by an `DataCell` object.

**Note:** This .NET class wraps the [AcDbDataCell::CellType](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcDbDataCell__CellType.html) ObjectARX enum.

### C#

```
public enum CellType {
  Unknown,
  Integer,
  Double,
  CharPtr,
  Point,
  ObjectId,
  HardOwnerId,
  SoftOwnerId,
  HardPtrId,
  SoftPtrId,
  Bool,
  Vector
}
```

### Visual Basic

```
Public Enum CellType
  Unknown
  Integer
  Double
  CharPtr
  Point
  ObjectId
  HardOwnerId
  SoftOwnerId
  HardPtrId
  SoftPtrId
  Bool
  Vector
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Unknown | Unspecified, default cell type |
| Integer | Signed 32-bit integer |
| Double | double |
| CharPtr | char \* |
| Point | `Point3d` |
| ObjectId | `ObjectId` |
| HardOwnerId | `HardOwnershipId` |
| SoftOwnerId | `SoftOwnershipId` |
| HardPtrId | `HardPointerId` |
| SoftPtrId | `SoftPointerId` |
| Bool | Boolean |
| Vector | `Vector3d` |
