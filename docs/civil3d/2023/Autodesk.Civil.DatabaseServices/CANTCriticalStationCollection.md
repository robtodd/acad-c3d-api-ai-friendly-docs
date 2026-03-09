This class represents a collection of CANTCriticalStation objects.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class CANTCriticalStationCollection : IEnumerable<CANTCriticalStation>
```

#### Visual Basic

```
Public NotInheritable Class CANTCriticalStationCollection _
	Implements IEnumerable(Of CANTCriticalStation)
```

#### Visual C++

```
public ref class CANTCriticalStationCollection sealed : IEnumerable<CANTCriticalStation^>
```

## Remarks

The SuperelevationCriticalStation objects in the collection are sorted by the station in each curve group. When one of the CANTCriticalStation object's station value changes,
the collection sorts automactically by the station value, which means the index is not stable.

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.CANTCriticalStationCollection\

## See Also

[CANTCriticalStationCollection Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/59fdaf01-156c-e763-ed29-69edf6ef67c4.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
