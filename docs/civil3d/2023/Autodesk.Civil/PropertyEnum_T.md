Property template for enumerations.

**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class PropertyEnum<T> : Property<int,int,Autodesk::Civil::CastOp<int,int> >
where T : struct, new()
```

#### Visual Basic

```
Public Class PropertyEnum(Of T As {Structure, New}) _
	Inherits Property<int,int,Autodesk::Civil::CastOp<int,int> >
```

#### Visual C++

```
generic<typename T>
where T : value class, gcnew()
public ref class PropertyEnum : public Property<int,int,Autodesk::Civil::CastOp<int,int> >
```

## Type Parameters

T

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Property<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)\
          Autodesk.Civil.PropertyEnum<T>\

## See Also

[PropertyEnum<T> Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/8a8d8539-4cb1-d7a8-4ea1-8c47017997f5.htm)

[Autodesk.Civil Namespace](_index.md)
