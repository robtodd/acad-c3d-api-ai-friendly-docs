The surface boundary style class

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSurfaceStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesSurfaceBaseStyle](SurfaceBaseStyle.md)\
      Autodesk.Civil.DatabaseServices.StylesSurfaceDirectionStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceDirectionStyle : SurfaceBaseStyle
```

#### VB

```
Public NotInheritable Class SurfaceDirectionStyle
	Inherits SurfaceBaseStyle
```

#### C++

```
public ref class SurfaceDirectionStyle sealed : public SurfaceBaseStyle
```

The SurfaceDirectionStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ColorScheme](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/64824d0f-9125-0cba-8ae8-9b721d275495.htm) | Gets or sets the color scheme name. |
|  | [DisplayEntityMode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2cb8f293-b6cf-445f-6b86-d63f65e2cf70.htm) | Gets or sets the DisplayType Specifies how the surface should be displayed/rendered. |
|  | [DisplayMode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/82366b18-2cd4-ae49-962a-1fd9732cfee7.htm) | Gets or sets the Display3dType enum value that specifies the appearance of surface elevations.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [ExaggerateElevationBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fe58cc57-8d90-b35c-8c74-02e7fc28195a.htm) | Gets or sets the double value by which the surface object component elevation values are scaled.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [FlattenToElevationBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6797ec72-0722-53ff-bcc5-24477f115c96.htm) | Gets or sets the double value to which the surface object component is flattened, or projected.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [GroupValuesBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cb596c8e-1281-4941-bc84-281080aa66cd.htm) | Gets or sets the GroupValuesByType Specifies how the surface directional data is grouped. |
|  | [LegendStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dc71e4fc-8660-6e58-f7e8-f775671c596b.htm) | Gets or sets the ObjectId value that specifies the surface direction legend style. |
|  | [LegendStyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/824abd7f-a4bb-5f78-e3a8-3f972926f4f3.htm) | Gets or sets the string value that specifies the surface direction legend style. |
|  | [NumberOfRanges](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9465dfe9-2d98-7af6-cc81-838046190957.htm) | Gets or sets the number of directional ranges. |
|  | [RangePrecision](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/99f866ba-c69f-b57a-b5b4-ca93e8fbb5bc.htm) | Gets or sets the PrecisionRangeType Specifies the precision to use for the directional ranges included in this style. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
