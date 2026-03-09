The base class for all baseline types.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class BaseBaseline : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### Visual Basic

```
Public MustInherit Class BaseBaseline _
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### Visual C++

```
public ref class BaseBaseline abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

## Remarks

A baseline is a 3D path defined by an alignment and a profile. A corridor is defined by
one or multiple baselines which serve as anchors for assemblies.

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServices.BaseBaseline\
      [Autodesk.Civil.DatabaseServices.Baseline](Baseline.md)\
      [Autodesk.Civil.DatabaseServices.HardcodedOffsetBaseline](HardcodedOffsetBaseline.md)\
      [Autodesk.Civil.DatabaseServices.OffsetBaseline](OffsetBaseline.md)\

## See Also

[BaseBaseline Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/4a2b1101-4f9d-a14c-1251-e483d44d0e04.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
