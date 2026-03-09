This class represents a collection of SuperelevationCriticalStation objects.

This class represents a collection of SuperelevationCriticalStation objects.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class SuperelevationCriticalStationCollection : IEnumerable<SuperelevationCriticalStation>
```

#### Visual Basic

```
Public NotInheritable Class SuperelevationCriticalStationCollection _
	Implements IEnumerable(Of SuperelevationCriticalStation)
```

#### Visual C++

```
public ref class SuperelevationCriticalStationCollection sealed : IEnumerable<SuperelevationCriticalStation^>
```

## Remarks

The SuperelevationCriticalStation objects in the collection are sorted by the station in each curve group. When one of the SuperelevationCriticalStation object's station value changes,
the collection sorts automactically by the station value, which means the index is not stable.

## Remarks

The SuperelevationCriticalStation objects in the collection are sorted by the station in each curve group. When one of the SuperelevationCriticalStation object's station value changes,
the collection sorts automactically by the station value, which means the index is not stable.

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.SuperelevationCriticalStationCollection\

## See Also

[SuperelevationCriticalStationCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/91c9e4f6-d0fb-c233-05b9-61f3924fed3c.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
